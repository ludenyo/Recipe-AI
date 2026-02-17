# Recipe AI (FastAPI)

FastAPI service that suggests recipes from pantry ingredients and returns missing-item shopping lists.

## Dependency management

This project now uses **`pyproject.toml`** as the source of truth for Python dependencies.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install .
```

## Run

```bash
uvicorn app.main:app --reload
```

## API Endpoints

- `GET /` → service metadata
- `GET /health` → health check
- `POST /api/v1/recipe/plan` → deterministic recipe planning

### Sample request

```json
{
  "ingredients": ["egg", "tomato", "onion", "oil"]
}
```
