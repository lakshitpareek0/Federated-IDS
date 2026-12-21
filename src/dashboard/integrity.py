"""Detect changes to reviewed local artifacts before deserialization."""

from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIGESTS = json.loads(Path(__file__).with_name("artifacts.json").read_text())


def verified_bytes(path: Path) -> BytesIO:
    name = path.resolve().relative_to(ROOT).as_posix()
    payload = path.read_bytes()
    if sha256(payload).hexdigest() != DIGESTS.get(name):
        raise ValueError("Unrecognized or modified dashboard artifact")
    return BytesIO(payload)
