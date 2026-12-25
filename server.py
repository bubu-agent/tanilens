"""TaniLens API server.

Serves the web app and exposes one endpoint, POST /api/diagnose, which runs
the TaniLens agent: NVIDIA Nemotron 3.5 Super VL on Nebius Token Factory
looks at the photo, then Kimi-K2.5 on the same Token Factory API writes the
7-day treatment plan. Optional Tavily grounding when TAVILY_API_KEY is set.

Run:
    pip install -r requirements.txt
    export NEBIUS_API_KEY=...        # from the Nebius Builder Program
    uvicorn server:app --host 0.0.0.0 --port 8000
    # then open http://localhost:8000

Without NEBIUS_API_KEY the server still runs and serves the app in DEMO
mode (three pre-computed sample cases); /api/diagnose returns 503 with a
clear message pointing at demo mode.
"""

from __future__ import annotations

import os

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import nebius

app = FastAPI(title="TaniLens", version="1.0.0")

WEB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "nebius_configured": bool(os.environ.get("NEBIUS_API_KEY")),
        "vision_model": nebius.VISION_MODEL,
        "planner_model": nebius.PLANNER_MODEL,
        "tavily_configured": bool(os.environ.get("TAVILY_API_KEY")),
        "mode": "live" if os.environ.get("NEBIUS_API_KEY") else "demo",
    }


@app.get("/api/demo-cases")
def demo_cases() -> dict:
    return {"cases": nebius.load_demo_cases()}


@app.post("/api/diagnose")
async def diagnose(
    photo: UploadFile = File(...),
    crop_hint: str = Form(""),
    use_tavily: bool = Form(False),
) -> dict:
    if not os.environ.get("NEBIUS_API_KEY"):
        raise HTTPException(
            status_code=503,
            detail=(
                "NEBIUS_API_KEY is not set on this server. "
                "Use DEMO mode in the app (three sample cases) or set the key "
                "from your Nebius Token Factory account."
            ),
        )
    image_bytes = await photo.read()
    if len(image_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Photo must be under 10 MB.")
    try:
        result = nebius.run_agent(image_bytes, crop_hint, use_tavily=use_tavily)
    except Exception as exc:  # noqa: BLE001 — surface provider errors plainly
        raise HTTPException(status_code=502, detail=f"Nebius call failed: {exc}") from exc
    return result.to_dict()


@app.get("/")
def index():
    return FileResponse(os.path.join(WEB_DIR, "index.html"))


app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
