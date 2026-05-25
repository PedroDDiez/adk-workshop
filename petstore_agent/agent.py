"""
Module 3 — petstore_agent

Goal: Build an agent whose tools are auto-generated from an OpenAPI spec.
No manual tool functions — ADK parses the spec and creates one tool per
operationId.

Solution: solutions/petstore_agent/agent.py
"""

from google.adk.agents import LlmAgent
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import \
    OpenAPIToolset

GEMINI_MODEL = "gemini-3-flash-preview"


# Mock Pet Store API spec.
# Three operations: listPets (GET), createPet (POST), showPetById (GET by id).
# Server: https://mock-pet-store-167467350929.europe-southwest1.run.app
openapi_spec_string = """
{
  "openapi": "3.0.0",
  "info": {
    "title": "Simple Pet Store API (Mock)",
    "version": "1.0.1",
    "description": "An API to manage pets in a store."
  },
  "servers": [
    {
      "url": "https://mock-pet-store-167467350929.europe-southwest1.run.app",
      "description": "Mock server Pet Store"
    }
  ],
  "paths": {
    "/get": {
      "get": {
        "summary": "List all pets",
        "operationId": "listPets",
        "parameters": [
          {"name": "limit",  "in": "query", "required": false, "schema": {"type": "integer"}},
          {"name": "status", "in": "query", "required": false,
           "schema": {"type": "string", "enum": ["available", "pending", "sold"]}}
        ],
        "responses": {"200": {"description": "A list of pets."}}
      }
    },
    "/post": {
      "post": {
        "summary": "Create a pet",
        "operationId": "createPet",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["name"],
                "properties": {
                  "name": {"type": "string"},
                  "tag":  {"type": "string"}
                }
              }
            }
          }
        },
        "responses": {"201": {"description": "Pet created."}}
      }
    },
    "/get?petId={petId}": {
      "get": {
        "summary": "Info for a specific pet",
        "operationId": "showPetById",
        "parameters": [
          {"name": "petId", "in": "path", "required": true, "schema": {"type": "integer"}}
        ],
        "responses": {
          "200": {"description": "Pet info."},
          "404": {"description": "Not found."}
        }
      }
    }
  }
}
"""


# TODO: Create an OpenAPIToolset from the spec above.
#
# Hint: OpenAPIToolset accepts:
#   - spec_str:      the JSON string above
#   - spec_str_type: "json"
#
# ADK will auto-generate one tool per operationId (listPets, createPet,
# showPetById).

petstore_toolset = None


# TODO: Create an LlmAgent and assign it to `root_agent`.
#
# Requirements:
#   - name:        "PetStoreAgent"
#   - model:       GEMINI_MODEL
#   - tools:       [petstore_toolset]   ← pass the toolset, not individual tools
#   - instruction: tell it to act as a Pet Store assistant that uses the
#                  available tools to fulfill user requests
#   - description: a short summary

root_agent = None
