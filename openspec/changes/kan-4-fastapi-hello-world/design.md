# Design: FastAPI Hello World Structured Scaffold

## Context

See `proposal.md` for motivation and scope. The repository is a greenfield directory with OpenSpec configured and `uv` (`0.11.31`) plus Python 3.12–3.15 installed locally. No Python package or backend runtime exists yet.

## Goals / Non-Goals

**Goals:**
- Provide a clean, idiomatic `src/`-layout Python package managed by `uv`.
- Separate app assembly (`main.py`), configuration (`config.py`), and HTTP routes (`routes/`) so new features and API versions can be added cleanly.
- Make local development (`uv run fastapi dev`), testing (`uv run pytest`), and linting/formatting (`uv run ruff`) zero-config out of the box.

**Non-Goals:**
- Authentication, persistence/database layer, Dockerfiles, or CI/CD workflows.
- Supporting multiple API versions beyond `/api/v1` in this initial scaffold.

## Decisions

### 1. Python 3.13 pinned via `.python-version` with `requires-python = ">=3.12"`
- **Rationale**: Python 3.13 is installed locally and has mature prebuilt wheels for FastAPI and Pydantic v2, while `>=3.12` keeps compatibility with standard LTS environments.
- **Alternative considered**: Pinning 3.15 (latest installed) — rejected to avoid ecosystem wheel/tooling friction on a starter scaffold.

### 2. `src/app/` package layout with `uv` build/package config
- **Rationale**: Using `src/app/` avoids accidental imports from the repository root during `pytest` runs and cleanly separates application code from `tests/` and tooling files.
- **Alternative considered**: Flat `main.py` at repo root — rejected because the goal is a structured scaffold ready to grow.

### 3. `fastapi[standard]` + `pydantic-settings` for runtime
- **Rationale**: `fastapi[standard]` bundles Uvicorn and the `fastapi dev` CLI, eliminating manual server setup. `pydantic-settings` provides typed, environment-overridable configuration (`app_name`, `api_v1_prefix`) in `src/app/config.py`.
- **Alternative considered**: Bare `fastapi` + `uvicorn` + `os.getenv` — less ergonomic for typed config and CLI workflows.

### 4. Router organization and path validation
- **Rationale**: Mount a root router (or root endpoint) for `GET /health` and a versioned `APIRouter(prefix=settings.api_v1_prefix)` for `/hello` and `/hello/{name}` in `src/app/routes/hello.py`. Use a FastAPI `create_app()` factory in `src/app/main.py` (exporting `app = create_app()`) so tests can instantiate fresh app instances cleanly. Validate `name` by stripping whitespace and raising HTTP `422` when empty.
- **Alternative considered**: Mounting `/health` under `/api/v1/health` — rejected because health probes conventionally target unversioned `/health`.

### 5. `pytest`, `httpx`, and `ruff` in `dependency-groups.dev`
- **Rationale**: FastAPI's `TestClient` requires `httpx`. `ruff` handles both linting and formatting in a single fast tool configured in `pyproject.toml`. Using PEP 735 `[dependency-groups]` integrates natively with `uv sync`.

## Risks / Trade-offs

- **Empty `name` segment in URL (`GET /api/v1/hello/`)** → FastAPI/Starlette may redirect or match `/api/v1/hello` depending on trailing slash handling; whitespace-only path segments (`%20%20`) will be explicitly validated and rejected with `422`.
- **`src/` layout import path in `pytest`** → Configure `uv` package installation (editable install via `[build-system]` with `hatchling` or `uv_build`, or `pythonpath = ["src"]` in `pyproject.toml`) so `import app` works reliably under `uv run pytest`.
