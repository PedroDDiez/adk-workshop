# Solutions

Reference implementations for the four workshop modules.

> ⚠️ **Don't peek before trying!** Each `agent.py` in the repo root is a stub
> with `# TODO` comments. The point of the workshop is to write those agents
> yourself. Come here when you're stuck or to compare your solution.

## Contents

| Folder | Module | Concepts |
|---|---|---|
| `coding_agent/` | 1 | `LlmAgent`, model, instruction |
| `weather_agent/` | 2 | Function tool, docstring → schema |
| `petstore_agent/` | 3 | `OpenAPIToolset`, REST tools |
| `multi_agents/` | 4 | `SequentialAgent`, `output_key`, state passing |

## Running a solution

`solutions/` is **reference only** — there are no `.env` files here.
Don't try to run from this folder directly. Instead:

1. Open the matching stub in the repo root (e.g. `weather_agent/agent.py`)
2. Copy the relevant bits from `solutions/weather_agent/agent.py`
3. Run with `adk web` or `adk run <module_name>` from the repo root

## Extra files

- `petstore_agent/cloudrun-function/` — source for the mock Pet Store API
  deployed on Cloud Run. You don't need to deploy it — there's already a
  live instance the agent talks to. Kept here for reference only.
