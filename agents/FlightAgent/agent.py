from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.agents import LlmAgent

def search_flights(origin: str, destination: str, date: str):
    """
    Example tool function to return flights.
    Replace with actual flight API call later.
    """
    return [
        {"flight": "XY123", "departure": date+" 08:00", "link": "https://booking.example.com/XY123"},
        {"flight": "XY456", "departure": date+" 14:00", "link": "https://booking.example.com/XY456"},
    ]

def create_agent() -> LlmAgent:
    return LlmAgent(
        model="gemini-2.5-pro",
        name="FlightAgent",
        instruction="""
        You are the Flight Information Agent.
        Your responsibility is to find flights from the given airport to the nearest airport to the place the user want to visit.
        **Core Tasks**:
        - find nearest Airport to given place
        - Look for flighs on the given dates for that particular Airport
        - Return the flights available and their links to get the boarding pass.
        """,
        tools=[search_flights]
    )

print("Flight Agent initialized successfully!")