# Google ADK Workshop

A hands-on workshop for building AI agents with [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/). You will progress through four modules of increasing complexity — from a single `LlmAgent` to a multi-agent pipeline — following the structure of the [full workshop](https://github.com/JHernandezElena/agentdev-gcp-workshop).

## Prerequisites

- **Python 3.10+** installed locally
- **Google Cloud account** with billing enabled
- **APIs enabled** in your project:
  ```bash
  gcloud services enable aiplatform.googleapis.com
  gcloud services enable discoveryengine.googleapis.com
  ```
- **Authentication** configured:
  ```bash
  gcloud auth login
  gcloud config set project studious-osprey-493310-r4
  gcloud auth application-default login
  gcloud auth application-default set-quota-project studious-osprey-493310-r4
  ```

## Setup

### 1. Create a virtual environment and install ADK

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

When you're done working on the workshop, exit the virtual environment with:

```bash
deactivate
```

### 2. Configure each module's `.env`

Every module folder ships with a `.env.example` pre-filled with the
workshop's default Google Cloud project (`studious-osprey-493310-r4`).
Copy it to `.env` in each module:

```bash
for d in coding_agent weather_agent petstore_agent multi_agents; do
  cp "$d/.env.example" "$d/.env"
done
```

The resulting `.env` looks like this:

```env
GOOGLE_GENAI_USE_VERTEXAI=TRUE
GOOGLE_CLOUD_LOCATION=global
GOOGLE_CLOUD_PROJECT=studious-osprey-493310-r4
```

> **Note:** `studious-osprey-493310-r4` is the default workshop project.
> If you want to run the modules against a different GCP project,
> change `GOOGLE_CLOUD_PROJECT` in each `.env` to your own project ID.

### 3. Run a module

ADK provides three ways to interact with an agent:

```bash
# Browser-based Dev UI (recommended — shows traces, sessions, evaluation)
adk web

# Interactive terminal
adk run <module>/

# Local REST API (FastAPI)
adk api_server
```

When using `adk web`, select the module from the dropdown after it starts on port 8000.

---

## Modules

Work through the modules in this order. Each builds on concepts from the previous.

### Module 1 — `coding_agent`

**Concepts:** `LlmAgent`, basic agent definition, model selection, `InMemoryRunner`.

A minimal agent that generates Python code from a natural language description. No tools — pure LLM instruction following. This is the foundation for all subsequent modules.

```bash
adk web
# Select: coding_agent
```

**What to try:**
- `Write a calculator that can only make sums`
- `Write a function to calculate the Fibonacci sequence`
- Explore the **Tracing**, **Sessions**, and **Evaluation** tabs in the Dev UI

---

### Module 2 — `weather_agent`

**Concepts:** Python functions as tools, tool registration, grounded responses.

Extends `LlmAgent` with a custom Python function (`get_weather`) registered as a tool. The agent decides autonomously when to call the tool based on user intent.

```bash
adk web
# Select: weather_agent
```

**What to try:**
- `What is the weather in Tokyo?`
- `Is it raining in London?`
- Ask about a city not in the tool — observe the fallback behavior

---

### Module 3 — `petstore_agent`

**Concepts:** `OpenAPIToolset`, auto-generated tools from an OpenAPI spec, REST API integration.

ADK parses an OpenAPI 3.0 spec and automatically generates callable tools — no manually written tool functions needed. The agent interacts with a live mock Pet Store API deployed on Cloud Run.

```bash
adk web
# Select: petstore_agent
```

**What to try:**
- `Show me the pets available`
- `Please add a new dog named 'Dukey'`
- `Get the pet with id 222`

---

### Module 4 — `multi_agents`

**Concepts:** `SequentialAgent`, multi-agent pipelines, state passing via `output_key`.

A pipeline of three specialized `LlmAgent`s that collaborate in sequence:

1. **CodeWriterAgent** — generates Python code from a spec, stores result in `state['generated_code']`
2. **CodeReviewerAgent** — reads `generated_code` from state, produces feedback in `state['review_comments']`
3. **CodeRefactorerAgent** — reads both keys and outputs the improved code in `state['refactored_code']`

The `SequentialAgent` orchestrates them in order; each agent communicates through shared session state via `output_key`.

```bash
adk web
# Select: multi_agents (shown as CodePipelineAgent)
```

**What to try:**
- `Write a function that calculates the nth Fibonacci number`
- `Write a REST API client for a weather service`
- Inspect the **Traces** to see each agent's individual outputs

---

## How to work through the modules

Each module folder in the repo root contains a **stub `agent.py`** with
`# TODO` comments. Your job is to fill them in.

When you get stuck (or to verify your work), check the reference
implementation in [`solutions/`](./solutions/).

```bash
# 1. Open the stub
$EDITOR weather_agent/agent.py

# 2. Implement the TODOs

# 3. Run it
adk web
# → select weather_agent in the dropdown

# 4. Compare with the reference (only when needed!)
$EDITOR solutions/weather_agent/agent.py
```

## Project Structure

```
ADK-Workshop/
├── coding_agent/             # Module 1 — STUB to fill in
│   ├── agent.py              #   ← your work goes here
│   ├── query.py              #   example: run agent via Python SDK
│   └── .env
├── weather_agent/            # Module 2 — STUB
│   ├── agent.py
│   └── .env
├── petstore_agent/           # Module 3 — STUB
│   ├── agent.py
│   └── .env
├── multi_agents/             # Module 4 — STUB
│   ├── agent.py
│   └── .env
│
├── solutions/                # 🔒 Reference implementations
│   ├── README.md
│   ├── coding_agent/agent.py
│   ├── weather_agent/agent.py
│   ├── petstore_agent/
│   │   ├── agent.py
│   │   └── cloudrun-function/  # Mock API source (Cloud Run)
│   └── multi_agents/agent.py
│
└── slides/                   # Reveal.js decks (concepts + hands-on)
    ├── concepts.html
    ├── index.html
    └── styles.css
```

## Key ADK Concepts Covered

| Concept | Module |
|---|---|
| `LlmAgent` — basic agent with instructions and model | All |
| `InMemoryRunner` — lightweight local orchestrator for dev/testing | 1 |
| Python function as a tool | 2 |
| `OpenAPIToolset` — tools auto-generated from OpenAPI 3.0 spec | 3 |
| `SequentialAgent` — ordered multi-agent pipeline | 4 |
| `output_key` — state passing between agents | 4 |
| `adk web` / `adk run` / `adk api_server` CLI | All |

## What Comes Next

This repo covers the first half of the full workshop. The complete workshop also includes:

| Topic | What you build |
|---|---|
| **Built-in tools** | RAG agent with `VertexAISearchTool` over enterprise documents |
| **MCP tools** | Agent that calls a remote MCP server deployed on Cloud Run |
| **A2A (Agent-to-Agent)** | Two agents communicating over the network via the A2A protocol |
| **Complex multi-agent** | `ParallelAgent` + `SequentialAgent` combining Google Search and Vertex AI Search |
| **Agent Engine** | Deploy and query an agent in production on Vertex AI |
| **Gemini Enterprise** | Expose your agent in the Gemini Enterprise interface |

See the [full workshop repo](https://github.com/JHernandezElena/agentdev-gcp-workshop) for those modules.

## Slides

Two Reveal.js decks (no build step needed). Both share the same DS styles via `slides/styles.css`.

### 🌐 Live

**👉 [adk-workshop.surge.sh](https://adk-workshop.surge.sh)** — landing page with links to both decks.

| Deck | URL | Purpose |
|---|---|---|
| **Concepts** | [adk-workshop.surge.sh/concepts.html](https://adk-workshop.surge.sh/concepts.html) | **Didactic** — what an agent is, the agent loop, tool types, workflow patterns, decision trees. Use this to introduce ADK conceptually. |
| **Hands-on** | [adk-workshop.surge.sh/handson.html](https://adk-workshop.surge.sh/handson.html) | **Hands-on** — one slide per module with code snippets. Use this while attendees work through the exercises. |

### 💻 Run locally

```bash
# From the repo root:
python -m http.server 8080
# → http://localhost:8080/slides/           (landing / index)
# → http://localhost:8080/slides/concepts.html
# → http://localhost:8080/slides/handson.html
```

> **Note:** `adk web` uses port 8000, so use a different port (8080) for the slides server to avoid conflicts.

### 🚀 Redeploy after edits

```bash
cd slides && surge . adk-workshop.surge.sh
```

---

## Resources

- [ADK Documentation](https://google.github.io/adk-docs/)
- [ADK GitHub](https://github.com/google/adk-python)
- [Agent Engine Deployment Docs](https://docs.cloud.google.com/agent-builder/agent-engine/deploy)
- [A2A Protocol Docs](https://google.github.io/adk-docs/a2a/)
- [Full Workshop Repo](https://github.com/JHernandezElena/agentdev-gcp-workshop)
