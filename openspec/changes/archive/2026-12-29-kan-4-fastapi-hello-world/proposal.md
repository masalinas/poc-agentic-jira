Jira: [KAN-4](https://masalinasgancedo.atlassian.net/jira/browse/KAN-4)

# Proposal: FastAPI Hello World Structured Scaffold

## Why

This repository currently has no Python application code or project configuration. Establishing a structured FastAPI "Hello World" scaffold managed with `uv` provides a clean, tested, and linted backend foundation that can scale into a production-ready API.

## What Changes

- Initialize a Python 3.13 (`requires-python = ">=3.12"`) project managed by `uv` (`pyproject.toml`, `.python-version`, `uv.lock`).
- Create a structured `src/app/` package layout with application factory (`main.py`), typed settings (`config.py`), and modular routing (`routes/`).
- Expose a versioned HTTP API under `/api/v1` with a root health endpoint:
  - `GET /health` returning `200 {"status": "ok"}`
  - `GET /api/v1/hello` returning `200 {"message": "Hello, World!"}`
  - `GET /api/v1/hello/{name}` returning `200 {"message": "Hello, <name>!"}` with validation rejecting blank/whitespace-only names (`422`)
- Configure development tooling: `pytest`, `httpx` (via FastAPI `TestClient`), and `ruff` for linting and formatting, along with automated endpoint tests in `tests/`.

## Capabilities

### New Capabilities

- `hello-api`: HTTP API providing root health checks and versioned (`/api/v1`) default and parameterized greeting endpoints.

### Modified Capabilities

<!-- None -->

## Acceptance Criteria

- `uv sync` installs runtime and development dependencies cleanly.
- `uv run fastapi dev src/app/main.py` starts the FastAPI application without errors.
- `GET /health`, `GET /api/v1/hello`, and `GET /api/v1/hello/{name}` match the specified status codes, JSON payloads, and validation rules.
- `uv run pytest` passes all endpoint tests.
- `uv run ruff check .` and `uv run ruff format --check .` pass with zero issues.

## Impact

- **New files**: `pyproject.toml`, `.python-version`, `uv.lock`, `src/app/__init__.py`, `src/app/main.py`, `src/app/config.py`, `src/app/routes/__init__.py`, `src/app/routes/hello.py`, `tests/test_hello.py`.
- **Dependencies**: `fastapi[standard]`, `pydantic-settings` (runtime); `pytest`, `httpx`, `ruff` (dev).
- **APIs**: Introduces `/health`, `/api/v1/hello`, and `/api/v1/hello/{name}`.
