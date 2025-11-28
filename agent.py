import os
import requests
from dotenv import load_dotenv
from mcp_server.save_trip import append_to_page
import uuid
load_dotenv()
from agents.PlacesAgent import create_place_agent

PLACES_AGENT_URL = os.getenv("PLACES_AGENT_URL", "http://localhost:8003/")
# HOTEL_AGENT_URL = os.getenv("HOTEL_AGENT_URL", "http://localhost:8002/invoke_task")
# FOOD_AGENT_URL = os.getenv("FOOD_AGENT_URL", "http://localhost:8001/invoke_task")

def run_trip_planner(location: str, days: int):
    """
    Orchestrates multiple sub-agents (Places, Hotels, Food) via A2A servers.
    Aggregates results and writes to Notion using MCP client.
    """

    payload = {
    "jsonrpc": "2.0",
    "method": "invoke_task",   # the JSON-RPC method the server exposes
    "params": {
        "tool_name": "get_places_list",
        "input": {"location": "Delhi", "number_of_days": 5}
    },
    "id": str(uuid.uuid4())  # unique id for this request
}

    # resp = requests.post(PLACES_AGENT_URL, json=payload)
    # resp.raise_for_status()
    # places_data = resp.json()
    places_agent = create_place_agent()
    places_data = places_agent.tools[0](location, days)
    hotels_data = {"hotels": []}
    food_data = {"food": []}


    final_trip = {  
        "location": location,
        "days": days,
        "places": places_data.get("places_to_visit", []),
        "hotels": hotels_data.get("hotels", []),
        "food": food_data.get("food", [])
    }

    title = f"Trip Plan - {location}"
    children = [
        f"Location: {location}",
        f"Days: {days}",
        "Places:",
        *places_data.get("places_to_visit", [])
    ]
    print(children)
    # notion_text = format_itinerary(children)
    # notion_page=append_to_page(notion_text)
    # children=format_itinerary_without_notes(children)
    notion_page=append_to_page(f"{children[:1498]}")

    return {"trip": final_trip, "notion": notion_page}


if __name__ == "__main__":
    result = run_trip_planner("Kedarnath", 6)
    print(result)
