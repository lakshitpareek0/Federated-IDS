"""Serve the built dashboard and API on one loopback port."""

import os
from pathlib import Path
import sys

import uvicorn
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def create_demo():
    from src.dashboard.main import app

    dist = ROOT / "frontend/dist"
    if not (dist / "index.html").is_file():
        raise RuntimeError(
            "Build the dashboard first with npm --prefix frontend run build"
        )
    app.mount("/assets", StaticFiles(directory=dist / "assets"), name="assets")

    def index():
        return FileResponse(dist / "index.html")

    for route in (
        "",
        "organisations",
        "experiments",
        "models",
        "inference",
        "detections",
        "settings",
        "privacy",
    ):
        app.add_api_route("/" + route, index, methods=["GET"], include_in_schema=False)
    return app


if __name__ == "__main__":
    os.chdir(ROOT)
    uvicorn.run(create_demo(), host="127.0.0.1", port=18003, proxy_headers=False)
