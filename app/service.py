from app.schemas import RecipeOption, RecipePlanRequest, RecipePlanResponse


RECIPE_CATALOG: dict[str, list[str]] = {
    "Tomato Omelette": ["eggs", "tomato", "onion", "salt", "oil"],
    "Garlic Butter Pasta": ["pasta", "garlic", "butter", "salt"],
    "Bean Rice Bowl": ["rice", "beans", "onion", "salt", "oil"],
    "Chicken Stir Fry": ["chicken", "onion", "garlic", "soy sauce", "oil"],
    "Veggie Salad": ["lettuce", "tomato", "cucumber", "olive oil", "salt"],
}


def _normalize_ingredient(value: str) -> str:
    return " ".join(value.strip().lower().split())


def _normalize_list(values: list[str]) -> list[str]:
    cleaned = [_normalize_ingredient(v) for v in values if v and v.strip()]
    return sorted(set(cleaned))


def _option_for_recipe(recipe_name: str, pantry: list[str]) -> RecipeOption:
    required = RECIPE_CATALOG[recipe_name]
    pantry_set = set(pantry)

    missing = [item for item in required if item not in pantry_set]
    available_count = len(required) - len(missing)
    score = round(available_count / len(required), 2) if required else 0.0

    return RecipeOption(
        name=recipe_name,
        required_ingredients=required,
        missing_ingredients=missing,
        match_score=score,
    )


def build_recipe_plan(payload: RecipePlanRequest) -> RecipePlanResponse:
    pantry = _normalize_list(payload.ingredients)
    if not pantry:
        raise ValueError("Please provide at least one valid ingredient.")

    options = [_option_for_recipe(name, pantry) for name in RECIPE_CATALOG]
    options.sort(key=lambda option: (-option.match_score, len(option.missing_ingredients)))

    recommended = options[0]
    alternatives = options[1:3]

    shopping_set: set[str] = set()
    for ingredient in recommended.missing_ingredients:
        shopping_set.add(ingredient)

    return RecipePlanResponse(
        pantry=pantry,
        recommended_recipe=recommended,
        alternatives=alternatives,
        shopping_list=sorted(shopping_set),
    )
