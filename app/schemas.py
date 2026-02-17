from pydantic import BaseModel, Field


class RecipePlanRequest(BaseModel):
    ingredients: list[str] = Field(
        ..., description="Ingredients available in the user's pantry/fridge"
    )


class RecipeOption(BaseModel):
    name: str
    required_ingredients: list[str]
    missing_ingredients: list[str]
    match_score: float


class RecipePlanResponse(BaseModel):
    pantry: list[str]
    recommended_recipe: RecipeOption
    alternatives: list[RecipeOption]
    shopping_list: list[str]
