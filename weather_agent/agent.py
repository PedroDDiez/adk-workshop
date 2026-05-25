"""
Module 2 — weather_agent

Goal: Extend an LlmAgent with a Python function as a tool.
The agent should decide *when* to call the tool based on user intent.

Solution: solutions/weather_agent/agent.py
"""

from google.adk.agents import LlmAgent

GEMINI_MODEL = "gemini-3-flash-preview"


# TODO: Define the `get_weather` function below.
#
# Requirements:
#   - Signature: get_weather(city: str) -> str
#   - Type hints are REQUIRED (ADK reads them to build the tool schema).
#   - Add a Google-style docstring:
#       * a one-line summary
#       * an Args: section describing `city`
#       * a Returns: section describing the output
#     ADK passes this docstring to the LLM so it knows what the tool does.
#   - Return hardcoded forecasts for at least 2 cities (e.g. Tokyo, London)
#   - For any other city, return a "no data" message.


# TODO: Create an LlmAgent and assign it to `root_agent`.
#
# Requirements:
#   - name:        "weather_agent"
#   - model:       GEMINI_MODEL
#   - instruction: tell it to use `get_weather` to answer weather questions.
#   - description: a short summary
#   - tools:       a list containing your `get_weather` function

root_agent = None
