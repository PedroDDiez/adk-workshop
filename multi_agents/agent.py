"""
Module 4 — multi_agents

Goal: Build a SequentialAgent pipeline of three specialists that share state
via `output_key`:

    CodeWriter  →  CodeReviewer  →  CodeRefactorer

Each agent's output is saved to session state. The next agent reads it by
referencing the key in its instruction with `{key_name}` — ADK injects the
value at runtime.

Solution: solutions/multi_agents/agent.py
"""

from google.adk.agents import LlmAgent, SequentialAgent

GEMINI_MODEL = "gemini-3-flash-preview"


# ── Agent 1 ─────────────────────────────────────────────────────────────────
# TODO: Build `code_writer_agent`.
#
# Requirements:
#   - name:        "CodeWriterAgent"
#   - model:       GEMINI_MODEL
#   - instruction: Python code generator. Output ONLY a python code block.
#   - description: short summary
#   - output_key:  "generated_code"
#                  → its output will be stored in state["generated_code"]

code_writer_agent = None


# ── Agent 2 ─────────────────────────────────────────────────────────────────
# TODO: Build `code_reviewer_agent`.
#
# Requirements:
#   - name:        "CodeReviewerAgent"
#   - model:       GEMINI_MODEL
#   - instruction: an expert Python code reviewer.
#                  IMPORTANT — inside the instruction, reference the previous
#                  agent's output using:
#                      {generated_code}
#                  ADK will substitute it with state["generated_code"] at
#                  runtime. Review criteria: correctness, readability,
#                  efficiency, edge cases, best practices. Output a bulleted
#                  list of feedback, or "No major issues found."
#   - description: short summary
#   - output_key:  "review_comments"

code_reviewer_agent = None


# ── Agent 3 ─────────────────────────────────────────────────────────────────
# TODO: Build `code_refactorer_agent`.
#
# Requirements:
#   - name:        "CodeRefactorerAgent"
#   - model:       GEMINI_MODEL
#   - instruction: a Python refactoring AI. Reference BOTH previous outputs:
#                      Code:    {generated_code}
#                      Review:  {review_comments}
#                  Apply review suggestions. If "No major issues found",
#                  return the code unchanged. Output ONLY the final code
#                  block in triple backticks.
#   - description: short summary
#   - output_key:  "refactored_code"

code_refactorer_agent = None


# ── Orchestrator ────────────────────────────────────────────────────────────
# TODO: Wrap the three agents in a SequentialAgent named "CodePipelineAgent"
#       and assign it to `root_agent`.
#
# Hint: SequentialAgent takes `sub_agents=[...]` in execution order.

root_agent = None
