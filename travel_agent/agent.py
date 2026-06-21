"""
Module n — travel_agent

Goal: Build a conversational travel assistant backed by the Stayforlong MCP server.
      The agent resolves place names to slugs before searching, collects missing
      search parameters from the user, and never fabricates hotel data or URLs.

MCP endpoint: https://mcp.pedrodiez.dev/sfl
Tools (exposed under the "travel_agent_" prefix):
  - travel_agent_suggest          — resolve a free-text place/hotel name to slugs
  - travel_agent_search_hotels    — list hotels for a city with availability and prices
  - travel_agent_get_hotel_detail — static info + room availability for one hotel

Note: today's date is baked into the instruction at import time. Restart the
process daily (or on each invocation in a serverless setup) to keep it current.
"""

import datetime

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_toolset import StreamableHTTPConnectionParams

GEMINI_MODEL = "gemini-3-flash-preview"


# TODO: Create an McpToolset and assign it to `travel_agent_toolset`.
#
# Hint: McpToolset accepts:
#   - connection_params: a StreamableHTTPConnectionParams with the MCP server URL
#   - tool_name_prefix:  a string prefix added to every tool name — use
#                        "travel_agent" so tools get stable, unique names
#
# ADK will auto-discover the tools exposed by the server:
#   - suggest          → resolve a free-text place/hotel name to slugs
#   - search_hotels    → list hotels for a city with availability and prices
#   - get_hotel_detail → static info + room availability for one hotel
#
# MCP server URL: https://mcp.pedrodiez.dev/sfl

travel_agent_toolset = None


# TODO: Create an LlmAgent and assign it to `root_agent`.
#
# Requirements:
#   - name:        "TravelAgent"
#   - model:       GEMINI_MODEL
#   - tools:       [travel_agent_toolset]  ← pass the toolset, not individual tools
#   - description: a short summary
#   - instruction: tell it to act as a Stayforlong travel assistant that:
#       * always responds in the user's language
#       * asks for destination, dates and number of adults before searching
#       * ALWAYS calls suggest first to resolve city/hotel names to slugs
#       * uses the slug from suggest's next_args to call search_hotels
#       * never fabricates hotel names, prices, availability or booking URLs
#       * highlights discounts and can compare two hotels side by side

_today = datetime.date.today().isoformat()

root_agent = None