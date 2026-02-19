from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).parent
INDEX_PATH = BASE_DIR / "index.html"


@app.get("/")
async def read_index():
    """Serve the project's `index.html` at the base endpoint."""
    return FileResponse(INDEX_PATH)


if __name__ == "__main__":
    # start with: python main.py  OR  uvicorn main:app --reload
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
