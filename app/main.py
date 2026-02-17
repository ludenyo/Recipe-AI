from fastapi import FastAPI

app = FastAPI(
    title="Recipe AI Agent",
    description="AI-assisted recipe generator from pantry ingredients",
    version="0.1.0",
)


@app.get("/", tags=["meta"])
def root() -> dict:
    return {
        "message": "Recipe AI Agent is running",
        "docs": "/docs",
        "milestone": 1,
    }


@app.get("/health", tags=["meta"])
def health() -> dict:
    return {"status": "ok"}
