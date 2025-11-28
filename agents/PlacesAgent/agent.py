from google.adk.agents import LlmAgent
from google.adk.sessions import InMemorySessionService
from pydantic import Field
from google.genai import Client
from dotenv import load_dotenv
import json
import os
import re

load_dotenv()

session = InMemorySessionService()

gemini_client=Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_places_list(location:str,number_of_days:int):
    prompt=f"""
     You are a travel planner.
    Location: {location}, Number of days: {number_of_days}.
    Generate a list for a given location based on the number of days given.
    Such that the places given by you can be visited in the given number of days.Be realistic such that we can tour for the given number of days
    Format:
    {{
        "location": "{location}",
        "number_of_days": {number_of_days},
        "places_to_visit": []
    }}
    """
    try: 
        response=gemini_client.models.generate_content(
            model="gemini-2.5-pro",
            contents=prompt,
        )
        # print(response)
        response_text = response.candidates[0].content.parts[0].text.strip()
        clean_text = re.sub(r"^```json\s*|\s*```$", "", response_text, flags=re.DOTALL)
        result_json = json.loads(clean_text)
    except Exception as e:
        print(f"[PlacesAgent] Gemini generation failed: {e}")
        result_json = {
            "location": location,
            "number_of_days": number_of_days,
            "places_to_visit": []
        }

    return result_json

def create_place_agent() -> LlmAgent:
    return LlmAgent(
        model="gemini-2.5-pro",
        name="PlacesAgent",
        instruction="""
        You are a travel planning assistant.
        Your job is to generate a list for a given location based on the number of days given. 
        """,
        tools=[get_places_list]
    )

root_agent=create_place_agent()
print("Places Agent initialized successfully!")

# itinerary = root_agent.tools[0]("Delhi", 10)  
# print(itinerary)
