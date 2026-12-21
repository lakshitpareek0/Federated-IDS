"""Shared access and file boundaries for the dashboard."""

import hmac
import json
import os
import uuid
from ipaddress import ip_address
from pathlib import Path

from fastapi import HTTPException, UploadFile
from starlette.requests import HTTPConnection
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from src.inference.ingestion import UniversalIngestionEngine

ROOT = Path(__file__).resolve().parents[2]
MOCK = ROOT / "data/mock/inference"
UPLOAD = ROOT / "artifacts/uploaded_datasets"
ROOT_SAMPLES = {"mock_cic_ids.csv", "test_cic_ids.csv", "test_inference.csv"}
MAX_UPLOAD = 10 * 1024 * 1024


class DashboardAccess:
    """Authorize before multipart parsing, including WebSocket handshakes."""

    def __init__(self, app: ASGIApp, origins: list[str]):
        self.app = app
        self.origins = origins
        self.key = os.getenv("IDS_API_KEY", "").strip()
        if self.key and (len(self.key) < 32 or not self.key.isascii()):
            raise ValueError("IDS_API_KEY needs at least 32 ASCII characters")

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] not in {"http", "websocket"}:
            return await self.app(scope, receive, send)
        conn = HTTPConnection(scope)
        origin = conn.headers.get("origin")
        try:
            local = bool(conn.client and ip_address(conn.client.host).is_loopback)
        except ValueError:
            local = False
        authorized = (
            hmac.compare_digest(
                conn.headers.get("authorization", "").encode(),
                f"Bearer {self.key}".encode(),
            )
            if self.key
            else local and conn.url.hostname in {"localhost", "127.0.0.1", "::1"}
        )
        if origin and origin not in self.origins:
            status = 403
        elif scope["type"] == "http" and (
            (scope["method"] == "GET" and scope["path"] in {"/health", "/api/health"})
            or (
                scope["method"] == "OPTIONS"
                and origin
                and "access-control-request-method" in conn.headers
            )
        ):
            status = 200
        else:
            status = 200 if authorized else 401
        if status == 200:
            await self.app(scope, receive, send)
        elif scope["type"] == "websocket":
            await send({"type": "websocket.close", "code": 1008})
        else:
            await JSONResponse({"detail": "Access denied"}, status_code=status)(
                scope, receive, send
            )


def validate_name(name: str) -> str:
    if (
        not name
        or len(name) > 200
        or any(c in name for c in "/\\:")
        or not name.isprintable()
        or Path(name).suffix.lower()
        not in UniversalIngestionEngine.SUPPORTED_EXTENSIONS
    ):
        raise HTTPException(400, "Invalid dataset filename or format")
    return name


def sample_path(name: str) -> Path:
    validate_name(name)
    path = MOCK / name
    if not path.exists() and name in ROOT_SAMPLES:
        path = ROOT / name
    if path.is_symlink() or not path.is_file() or path.resolve().parent != path.parent:
        raise HTTPException(404, "Unknown sample")
    return path


def registered_path(value: str, *, model: bool = False) -> Path:
    if (
        ".." in Path(value).parts
        or not value
        or value.startswith(("//", "\\\\"))
        or not value.isprintable()
    ):
        raise HTTPException(400, "Invalid file path")
    path = (ROOT / value).resolve()
    if model:
        allowed = path.is_relative_to(ROOT / "models") and path.suffix == ".pth"
    else:
        validate_name(path.name)
        allowed = path.parent in {MOCK, UPLOAD} or (
            path.parent == ROOT and path.name in ROOT_SAMPLES
        )
    if not allowed or not path.is_file():
        raise HTTPException(400, "File outside registry or unavailable")
    return path


async def save_upload(file: UploadFile) -> Path:
    name = validate_name(file.filename or "")
    if file.size is not None and file.size > MAX_UPLOAD:
        raise HTTPException(413, "Dataset exceeds 10 MiB")
    UPLOAD.mkdir(parents=True, exist_ok=True)
    path = UPLOAD / (uuid.uuid4().hex + Path(name).suffix.lower())
    size = 0
    with path.open("xb") as stream:
        try:
            while chunk := await file.read(256 * 1024):
                size += len(chunk)
                if size > MAX_UPLOAD:
                    raise HTTPException(413, "Dataset exceeds 10 MiB")
                stream.write(chunk)
            if not size:
                raise HTTPException(400, "Empty dataset")
        except BaseException:
            stream.close()
            path.unlink(missing_ok=True)
            raise
    return path


def parse_mapping(raw: str) -> dict[str, str]:
    try:
        mapping = json.loads(raw)
    except ValueError:
        raise HTTPException(400, "Invalid mapping JSON") from None
    if not isinstance(mapping, dict) or not all(
        isinstance(v, str) for v in mapping.values()
    ):
        raise HTTPException(400, "Expected a mapping of column names")
    return mapping


def csv_cell(value: object) -> object:
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value
