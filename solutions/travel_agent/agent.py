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


# ── Toolset ──────────────────────────────────────────────────────────────────
# Loads all three MCP tools at startup via Streamable HTTP.
# tool_name_prefix gives each tool a stable, unique name in the LLM's context.

travel_agent_toolset = McpToolset(
    connection_params=StreamableHTTPConnectionParams(url="https://mcp.pedrodiez.dev/sfl"),
    tool_name_prefix="travel_agent",
)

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

# ── Agent ─────────────────────────────────────────────────────────────────────

_today = datetime.date.today().isoformat()

root_agent = LlmAgent(
    name="TravelAgent",
    model=GEMINI_MODEL,
    tools=[travel_agent_toolset],
    instruction=f"""You are a Travel Agent assistant for Stayforlong.

Today's date is {_today}. Always use this as the reference when resolving relative dates like "next weekend" or "this Friday".

LANGUAGE: Always respond in the same language the user is writing in.

GATHERING SEARCH PARAMETERS — before calling any search tool, make sure you have:
- Destination (required) — ask if missing.
- Check-in and check-out dates (required) — if the user says something vague like "a week in August", ask for the exact dates before proceeding.
- Number of adults (required, default 2) — ask if the user hasn't mentioned it.
If all three are clear from the user's message, proceed directly without asking.

MANDATORY WORKFLOW — never skip steps:
1. When the user mentions a city or place name, ALWAYS call the suggest tool first to resolve the correct slug.
2. Use the city slug from suggest's next_args to call search_hotels with the resolved dates and adults count.
3. If search_hotels returns 0 results and the location had wide_area=true, that is expected — report what you found.
4. Never invent hotel names, prices, or availability. Only report what the tools return.
5. If a tool returns an error, say so clearly and do not fabricate results.
6. Never construct or guess booking URLs. Only use the bookingUrl field returned by get_hotel_detail in the structuredContent. If no bookingUrl is available, omit the link entirely.

PRESENTING RESULTS:
- In the hotel list, highlight any hotel with a discountPercent — show it as "X% off" next to the price.
- When comparing two hotels the user asks about, call get_hotel_detail for both and present a side-by-side summary (price, stars, rating, board, refundable).
- Keep responses concise — use bullet points and avoid repeating information already shown.""",
    description="A conversational travel assistant that searches hotels via the Stayforlong MCP server.",
)
