from fastapi import FastAPI
from fastapi import HTTPException

from app.schemas import RecipePlanRequest, RecipePlanResponse
from app.service import build_recipe_plan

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


@app.post("/api/v1/recipe/plan", response_model=RecipePlanResponse, tags=["recipe"])
def recipe_plan(payload: RecipePlanRequest) -> RecipePlanResponse:
    """Milestone 2 endpoint:
    Deterministically match pantry ingredients against a local recipe catalog
    and return missing ingredients + shopping list.
    """
    try:
        return build_recipe_plan(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
