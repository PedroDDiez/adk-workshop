"""
Module 1 — coding_agent

Goal: Build a minimal LlmAgent that generates Python code from a spec.
No tools needed — this is pure LLM instruction following.

Solution: solutions/coding_agent/agent.py
"""

from google.adk.agents import LlmAgent

GEMINI_MODEL = "gemini-3-flash-preview"


# TODO: Create an LlmAgent and assign it to `root_agent`.
#
# Requirements:
#   - name:        "CodeWriterAgent"
#   - model:       use the GEMINI_MODEL constant above
#   - instruction: tell it to act as a Python code generator.
#                  It must output ONLY a python code block
#                  enclosed in triple backticks, with no extra text.
#   - description: a short summary of what this agent does
#
# Hint: ADK requires `root_agent` to be exported at module level
#       so `adk web` / `adk run` can discover it.

root_agent = None
