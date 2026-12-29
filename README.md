# Description

A Proof of Concept (PoC) demonstrating an **agentic, spec-driven development workflow** that connects **OpenSpec** planning artifacts with **Jira** through the **Atlassian MCP (Model Context Protocol)** server.

## Overview

This repository explores how an AI coding agent can manage the full lifecycle of a software change—from discovery and specification to implementation and ticket updates—while keeping Jira synchronized as the source of work tracking:

- **Spec-driven planning ([OpenSpec](openspec/config.yaml))**: Changes are captured as structured `proposal.md`, `specs/`, `design.md`, and `tasks.md` artifacts before writing application code.
- **Jira integration via MCP ([.agents/mcp_config.json](.agents/mcp_config.json))**: Connects the agent to Atlassian Cloud (`https://mcp.atlassian.com/v2/mcp`) via `mcp-remote` so it can read, create, comment on, and transition Jira issues in project `KAN`.
- **Sample backend workload**: A structured Python + `uv` + FastAPI "Hello World" service (planned under `openspec/changes/kan-4-fastapi-hello-world/`).

## Agentic Workflow

![Agentic Workflow](./docs/images/openspec-jira-workflow.png)

### Conventions Enforced by `openspec/config.yaml`

- **Naming**: Change folders and branches follow `<jira-key>-<short-slug>` (lowercase kebab-case for OpenSpec changes, e.g., `kan-4-fastapi-hello-world`).
- **Proposals**: Start with the Jira ticket key and URL on the first line, followed by summary, scope, and acceptance criteria.
- **Apply**: Verify the linked Jira ticket is in progress before modifying application code.
- **Tasks & Archive**: Include commenting on the Jira ticket with a summary of changes/PR link and moving the ticket to review/done.

## Repository Structure

```
poc-agentic-jira/
+-- .agents/
|   +-- mcp_config.json                     # Atlassian MCP server configuration
+-- openspec/
|   +-- config.yaml                         # OpenSpec schema, Jira context, rules, and operation guidance
|   +-- specs/                              # Durable project specifications (synced on archive)
|   +-- changes/
|       +-- kan-4-fastapi-hello-world/      # Active change: FastAPI Hello World scaffold (Jira KAN-4)
|           +-- proposal.md
|           +-- design.md
|           +-- specs/hello-api/spec.md
|           +-- tasks.md
+-- README.md
```

## Current PoC Change: FastAPI Hello World (`KAN-4`)

The first end-to-end change tracked in this PoC is **[KAN-4](https://masalinasgancedo.atlassian.net/jira/browse/KAN-4)** (`openspec/changes/kan-4-fastapi-hello-world/`), which plans a structured Python 3.13 + `uv` + FastAPI backend:

| Endpoint | Response | Description |
| --- | --- | --- |
| `GET /health` | `200 {"status": "ok"}` | Root health check |
| `GET /api/v1/hello` | `200 {"message": "Hello, World!"}` | Versioned default greeting |
| `GET /api/v1/hello/{name}` | `200 {"message": "Hello, <name>!"}` | Versioned parameterized greeting (`422` on blank/whitespace) |

Planned layout once implemented:

```
pyproject.toml / .python-version / uv.lock
src/app/
  +-- main.py           # FastAPI app factory
  +-- config.py         # Typed pydantic-settings configuration
  +-- routes/hello.py   # Health and /api/v1 greeting routes
tests/
  +-- test_hello.py     # pytest + httpx (TestClient) endpoint tests
```

## Prerequisites

- **Python** `>=3.12` (pinned to `3.13`) and **[uv](https://docs.astral.sh/uv/)**
- **OpenSpec CLI** (`openspec`)
- **Node.js / `npx`** (used by `.agents/mcp_config.json` to launch `mcp-remote`)
- **Atlassian Jira access** to project `KAN`

## Useful Commands

```bash
# Inspect OpenSpec changes and status
openspec list
openspec status --change kan-4-fastapi-hello-world
openspec validate kan-4-fastapi-hello-world --strict

# Once KAN-4 is implemented (via /openspec-apply-change):
uv sync
uv run fastapi dev src/app/main.py
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

## OpenSpecUI

[OpenSpecUI](https://github.com/jixoai/openspecui) provides a local web UI to browse, inspect, and track OpenSpec proposals, specs, designs, tasks, and archived changes visually instead of only using the CLI.

### Running OpenSpecUI

Run directly from the repository root without installing globally:

```bash
npx openspecui@latest
```

Or with Bun:

```bash
bunx openspecui@latest
```

Optional global installation:

```bash
npm install -g openspecui
openspecui
```

Common options:

```bash
# Specify a custom project directory or port
npx openspecui@latest . --port 3200

# Export a static documentation snapshot
npx openspecui@latest export -o ./dist
```

## Walkthrough Screenshots

The following screenshots capture the end-to-end flow: initializing the Atlassian MCP server in the agent CLI, authorizing Jira access, creating and transitioning the task in Jira from OpenSpec, inspecting artifacts in OpenSpecUI, implementing and committing the change on a feature branch, archiving with main spec sync, and moving the Jira ticket to **Finalizado** (Done).

### 1. Initializing the Atlassian MCP Server
Starting the agent CLI (`agy`) in the OpenSpec-initialized repository triggers the `atlassian` MCP server initialization.

![Initializing Atlassian MCP in the agent CLI](docs/images/1_agent_initialize_mcp_atlassian.png)

### 2. Selecting the Atlassian Site & Workspace
During the OAuth flow, select the target Atlassian site/workspace that the `MCP CLI Proxy` will access for Jira and Confluence.

![Selecting Atlassian site and workspace](docs/images/2_account_mcp_atlassian.png)

### 3. Reviewing and Approving MCP Permissions
Review and accept the requested permissions (`Read`, `Write`, and `Search`) so the agent can inspect, create, and update Jira issues on your behalf.

![Reviewing MCP permissions in Atlassian](docs/images/3_permission_agent_mcp_atlassian.png)

### 4. OAuth Authorization Confirmation
Once permissions are approved, Atlassian confirms that authorization succeeded and you can return to the CLI.

![Atlassian OAuth authorization successful](docs/images/4_success_config_mcp_atlassian.png)

### 5. Atlassian MCP Tools Active in the Agent CLI
After restarting the CLI session, the `atlassian` MCP server connects and exposes its Jira and Confluence tools (`createJiraIssue`, `addOrEditJiraIssueComment`, etc.).

![Atlassian MCP tools loaded in the agent CLI](docs/images/5_agent_config_mcp_atlassian.png)

### 6. Jira Task Automatically Created & Moved to "En curso"
When creating the OpenSpec change, the agent automatically creates task `KAN-4` (*FastAPI Hello World structured scaffold with uv*) on the Jira board and transitions it to **En curso** (In Progress).

![Jira board showing KAN-4 in progress](docs/images/6_jira_agentic_task.png)

### 7. Jira Task Details
Opening `KAN-4` shows the full structured description, scope, endpoints, and acceptance criteria populated automatically by the agent.

![Detailed view of Jira task KAN-4](docs/images/7_jira_agentic_task_detail.png)

### 8. Viewing the Proposal in OpenSpecUI
OpenSpecUI displays the generated `proposal.md` for `kan-4-fastapi-hello-world` (4/4 planning artifacts complete) with a direct link to `KAN-4`.

![OpenSpecUI proposal view for KAN-4](docs/images/8_openspec_jira_proposal.png)

### 9. Viewing the Implementation Tasks in OpenSpecUI
OpenSpecUI renders the `tasks.md` checklist ready for `/openspec-apply-change`, including the final task to comment on Jira ticket `KAN-4` with the PR link and summary.

![OpenSpecUI tasks view for KAN-4](docs/images/9_opensepc_jira_tasks.png)

### 10. Applying the Change via `/openspec-apply-change`
Running `/openspec-apply-change` implements the FastAPI scaffold, routes, tests, and quality checks (`ruff`, `pytest`, and `fastapi dev`), then pauses before the Jira/PR task when confirmation or MCP tools are needed.

![Applying the OpenSpec change in the agent CLI](docs/images/10-apply_change.png)

### 11. Creating the Branch, Committing, and Updating Jira via MCP
After restarting the `atlassian` MCP server, the agent creates the `KAN-4-fastapi-hello-world` branch, commits the implementation, comments on `KAN-4` with the summary and compare link, and completes the remaining task.

![Creating branch, committing, and updating Jira via Atlassian MCP](docs/images/11-commit-change.png)

### 12. Feature Branch Created Following Naming Convention
`git branch` confirms the repository is on the new `KAN-4-fastapi-hello-world` branch matching the `<JIRA-KEY>-<short-slug>` convention defined in `openspec/config.yaml`.

![Git branch showing KAN-4-fastapi-hello-world](docs/images/12-branch-change.png)

### 13. Archiving the Change & Syncing Main Specs
Archiving the change syncs the `hello-api` delta spec to `openspec/specs/hello-api/spec.md`, validates it with `openspec validate --specs`, moves the change to `openspec/changes/archive/2026-12-29-kan-4-fastapi-hello-world/`, posts a technical summary comment to `KAN-4`, and transitions the ticket to **Finalizado**.

![Archiving the OpenSpec change and syncing main specs](docs/images/13-archive-change.png)

### 14. Jira Task Automatically Moved to "Finalizado"
Back on the Jira board, `KAN-4` (*FastAPI Hello World structured scaffold with uv*) now appears in the **Finalizado** column, completing the end-to-end agentic lifecycle.

![Jira board showing KAN-4 completed in Finalizado](docs/images/14-jira-task-done.png)

### 15. Completed Jira Task Detail View
Opening `KAN-4` confirms the ticket is marked **Finalizado** (**Listo**) with its full scope, acceptance criteria, and agent-posted activity comments.

![Detailed view of completed Jira task KAN-4](docs/images/15-jira-task-done-detail.png)
