#!/usr/bin/env python
"""
Run script for Federated Learning IDS Dashboard Server.
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv

load_dotenv(project_root / ".env")

if __name__ == "__main__":
    import uvicorn

    host = os.getenv("APP_HOST", "127.0.0.1")
    port = int(os.getenv("APP_PORT", "8000"))
    debug = os.getenv("DEBUG", "false").lower() == "true"

    print(f"Starting server on {host}:{port} (debug={debug})")
    uvicorn.run(
        "src.dashboard.main:app",
        host=host,
        port=port,
        reload=debug,
        proxy_headers=False,
        log_level="debug" if debug else "info",
    )
