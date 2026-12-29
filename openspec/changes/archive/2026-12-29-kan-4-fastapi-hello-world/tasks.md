# Tasks

## 1. Project & Tooling Setup

- [x] 1.1 Create `.python-version` (`3.13`) and `pyproject.toml` configured for `uv` with `requires-python = ">=3.12"`, `src/` layout package config, runtime dependencies (`fastapi[standard]`, `pydantic-settings`), dev dependencies (`pytest`, `httpx`, `ruff`), and `ruff`/`pytest` settings; verify `uv sync` succeeds and generates `uv.lock`.
- [x] 1.2 Create the `src/app/` and `src/app/routes/` package directories with `__init__.py` and `src/app/config.py` defining typed `Settings` (`app_name`, `api_v1_prefix = "/api/v1"`); verify `uv run python -c "from app.config import Settings; print(Settings())"` succeeds.

## 2. Hello API & Application Wiring

- [x] 2.1 Implement `src/app/routes/hello.py` with `GET /health` (`{"status": "ok"}`), `GET /api/v1/hello` (`{"message": "Hello, World!"}`), and `GET /api/v1/hello/{name}` (trimming `name`, returning `{"message": "Hello, <name>!"}`, and raising HTTP `422` for blank/whitespace-only names), and wire them in `src/app/main.py` via `create_app()` and `app = create_app()`.
- [x] 2.2 Add `tests/test_hello.py` using FastAPI `TestClient` covering `/health`, `/api/v1/hello`, `/api/v1/hello/Alice`, `/api/v1/hello/%20Alice%20`, and whitespace-only `422` validation; verify `uv run pytest` passes all tests.

## 3. Quality Checks & Jira Update

- [x] 3.1 Run `uv run ruff check .`, `uv run ruff format --check .`, `uv run pytest`, and verify `uv run fastapi dev src/app/main.py` starts without errors.
- [x] 3.2 Comment on Jira ticket [KAN-4](https://masalinasgancedo.atlassian.net/jira/browse/KAN-4) with the PR link and a summary of changes.
