from google.adk.agents import LlmAgent
from mcp_client import book_hotel

def search_hotels(city: str, checkin: str, checkout: str):
    """
    Tool for the agent to fetch hotel booking info.
    """
    return book_hotel(city, checkin, checkout)

def create_agent() -> LlmAgent:
    return LlmAgent(
        model="gemini-2.5-pro",
        name="HotelAgent",
        instruction="""
        You are a Hotel Booking Agent.
        Your responsibility is to find hotels for a user in a specified city and date range.
        Always return a structured JSON containing hotel name, price, and booking link.
        """,
        tools=[search_hotels],
    )
    
print("Hotel Agent initialized successfully!")
