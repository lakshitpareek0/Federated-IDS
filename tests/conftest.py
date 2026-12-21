"""Never connect the suite to the operator's database."""

import os
import pytest
from pathlib import Path
from tempfile import TemporaryDirectory

sandbox = TemporaryDirectory()
os.environ["DATABASE_URL"] = (
    "sqlite+aiosqlite:///" + (Path(sandbox.name) / "suite.db").as_posix()
)
os.environ["IDS_API_KEY"] = ""
os.environ["CORS_ORIGINS"] = "http://localhost:3000"


def pytest_sessionfinish(session, exitstatus):
    sandbox.cleanup()


@pytest.fixture(autouse=True)
def isolate_uploads(monkeypatch, tmp_path):
    from src.dashboard import security

    from src.dashboard.services import inference_runner

    monkeypatch.setattr(security, "UPLOAD", tmp_path)
    monkeypatch.setattr(inference_runner, "RESULTS_DIR", tmp_path)
