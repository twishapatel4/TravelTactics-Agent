import requests
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.agents.llm_agent import LlmAgent

MCP_HOST = ""

def book_hotel(city: str, checkin: str, checkout: str):
    """
    Call MCP server to get hotel options and booking links.
    """
    try:
        response = requests.post(
            f"{MCP_HOST}/hotel_booking",
            json={"city": city, "checkin": checkin, "checkout": checkout},
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e), "hotels": []}
