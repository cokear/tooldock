import os
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
import uvicorn
from fastapi.responses import FileResponse


BASE_DIR = Path(__file__).resolve().parent
ASSET_FILES = {
    "index.html",
    "styles.css",
    "app.js",
    "tools.js",
    "favicon.ico",
    "logo.png",
    "placeholder.svg",
    "robots.txt",
}


def get_port() -> int:
    for key in ("SERVER_PORT", "PORT", "APP_PORT", "ALLOCATED_PORT"):
        value = os.getenv(key)
        if value:
            try:
                return int(value)
            except ValueError:
                continue
    return 3000


app = FastAPI(title="Tool Launcher")


@app.get("/")
def root() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")


@app.get("/status")
def status() -> dict:
    return {
        "status": "running",
        "tool_ready": (BASE_DIR / "tool").exists(),
        "time": datetime.now(timezone.utc).isoformat(),
        "port": get_port(),
    }


@app.get("/{filename}")
def static_file(filename: str) -> FileResponse:
    if filename not in ASSET_FILES:
        raise HTTPException(status_code=404, detail="Not Found")
    return FileResponse(BASE_DIR / filename)


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=get_port(),
        reload=False,
        log_level="error",
        access_log=False,
    )
