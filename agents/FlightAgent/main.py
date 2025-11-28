from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.sessions import InMemorySessionService
from agent import create_agent

app = FastAPI()
session = InMemorySessionService()
agent = create_agent()

class FlightRequest(BaseModel):
    origin: str
    destination: str
    boardingDate: str 
    departureDate: str

@app.post("/get_flights")
def get_flights(request: FlightRequest):
    # The agent uses its tools to handle the request
    response = agent.run(
        f"Find flights from {request.origin} to {request.destination} on {request.boardingDate} and from {request.destination} to {request.origin} on {request.departureDate}"
    )
    return {"flights": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)