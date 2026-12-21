"""Regression checks for access, file handling and reported metrics."""

import asyncio
import io
import json

import pytest
from fastapi import HTTPException, UploadFile
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from src.dashboard import security
from src.dashboard.integrity import DIGESTS, ROOT, verified_bytes
from src.dashboard.main import app


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setattr(security, "UPLOAD", tmp_path)
    app.middleware_stack = None
    with TestClient(
        app, base_url="http://localhost", client=("127.0.0.1", 4000)
    ) as http:
        yield http
    app.middleware_stack = None


def test_origin_and_bad_inputs(client):
    assert client.get("/health").json()["database"] == "connected"
    assert client.get("/api/organisations").json()["total"] == 4
    url = "/api/inference/analyze-sample"
    assert (
        client.post(url, headers={"Origin": "https://untrusted.example"}).status_code
        == 403
    )
    assert (
        client.post(url, data={"sample_file": "../test_inference.csv"}).status_code
        == 400
    )
    assert client.post(url, data={"sample_file": "missing.csv"}).status_code == 404
    assert (
        client.get("/api/stats", headers={"Host": "external.example"}).status_code
        == 401
    )
    assert (
        client.post(
            "/api/inference/analyze-csv", files={"file": ("a.exe", b"x")}
        ).status_code
        == 400
    )


def test_key_and_websocket(monkeypatch):
    key = "x" * 32
    monkeypatch.setenv("IDS_API_KEY", key)
    app.middleware_stack = None
    with TestClient(app) as http:
        assert http.get("/api/stats").status_code == 401
        assert (
            http.get(
                "/api/stats", headers={"Authorization": "Bearer " + key}
            ).status_code
            == 200
        )
        with pytest.raises(WebSocketDisconnect):
            with http.websocket_connect("/ws"):
                pass
    app.middleware_stack = None


@pytest.mark.parametrize(
    "name", ["../a.csv", r"..\a.csv", "/a.csv", "x:ads.csv", "x\n.csv"]
)
def test_names(name):
    with pytest.raises(HTTPException):
        security.sample_path(name)


def test_upload_cleanup(monkeypatch, tmp_path):
    monkeypatch.setattr(security, "UPLOAD", tmp_path)
    monkeypatch.setattr(security, "MAX_UPLOAD", 4)
    for data, code in [(b"", 400), (b"12345", 413)]:
        with pytest.raises(HTTPException) as exc:
            asyncio.run(
                security.save_upload(UploadFile(io.BytesIO(data), filename="input.csv"))
            )
        assert exc.value.status_code == code
        assert not list(tmp_path.iterdir())
    path = asyncio.run(
        security.save_upload(UploadFile(io.BytesIO(b"a\n1"), filename="input.csv"))
    )
    assert path.name != "input.csv"
    assert security.registered_path(str(path)).read_bytes() == b"a\n1"
    with pytest.raises(HTTPException):
        security.registered_path("reports/model_comparison.json")


def test_artifact_integrity(monkeypatch):
    for name in DIGESTS:
        assert verified_bytes(ROOT / name).read(1)
    name = next(iter(DIGESTS))
    monkeypatch.setitem(DIGESTS, name, "")
    with pytest.raises(ValueError):
        verified_bytes(ROOT / name)


def test_export_and_overrides():
    assert security.csv_cell(" =1+1") == "' =1+1"
    assert security.csv_cell(-2) == -2
    for raw in ("{", "[]", '{"k":1}'):
        with pytest.raises(HTTPException):
            security.parse_mapping(raw)


def test_report_arithmetic():
    report = json.loads(
        (ROOT / "reports/model_comparison.json").read_text(encoding="utf8")
    )
    for model in report["models"].values():
        m = model["metrics"]
        (tn, fp), (fn, tp) = m["confusion_matrix"]
        assert tn + fp + fn + tp == 504473
        assert (tn + tp) / 504473 == pytest.approx(m["accuracy"])
        assert 2 * tp / (2 * tp + fp + fn) == pytest.approx(m["f1"])


def test_synthetic_session_and_export(client):
    response = client.post(
        "/api/inference/analyze-csv",
        files={"file": ("session.csv", (ROOT / "examples/session.csv").read_bytes())},
    )
    assert response.status_code == 200
    profile = response.json()
    assert (profile["rows"], profile["columns"]) == (5, 10)
    data = {"dataset_id": profile["dataset_id"], "name": "Synthetic sessions"}
    url = "/api/inference/run-on-dataset"
    assert client.post(url, data={**data, "max_rows": 25001}).status_code == 422
    result = client.post(url, data=data)
    assert result.status_code == 200
    job = "/api/inference/" + result.json()["id"]
    assert len(client.get(job + "/stages").json()["stages"]) == 18
    export = client.get(job + "/export")
    assert export.status_code == 200
    assert "Synthetic sessions" not in export.headers["content-disposition"]
    assert export.text.startswith("Record Index,")
