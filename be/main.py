from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

app = FastAPI(title="Video analysis interview")
index_path = Path(__file__).resolve().parents[1] / "fe" / "index.html"


@app.get(path="/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(path=index_path)


async def analyze_video(*, content: bytes) -> str:
    return f"Sample report for a video with {len(content)} bytes."


@app.post(path="/analyze")
async def analyze() -> None:
    raise HTTPException(status_code=501, detail="Implement video analysis here.")
