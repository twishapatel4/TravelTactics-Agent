import logging
import uvicorn
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentSkill
from google.adk.artifacts import InMemoryArtifactService
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner

from agent import create_place_agent
from agent_executor import PlacesAgentExecutor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    host = "0.0.0.0"
    port = 8003

    # -------------------------
    # Agent metadata
    # -------------------------
    capabilities = AgentCapabilities(streaming=True)
    skill = AgentSkill(
        id="generate_places",
        name="generate_places",
        description="Generates a travel itinerary for a location and number of days",
        tags=["travel", "planning"],
        examples=["Generate the list of places to visit in Paris for 5 days"],
    )
    
    agent_card = AgentCard(
        name="PlacesAgent",
        description="An agent that provides travel destination suggestions for a user.",
        url=f"http://{host}:{port}/",
        version="1.0.0",
        defaultInputModes=["text/plain"],
        defaultOutputModes=["text/plain"],
        capabilities=capabilities,
        skills=[skill],
    )

    # -------------------------
    # ADK Agent runner
    # -------------------------
    adk_agent = create_place_agent()
    runner = Runner(
        app_name=agent_card.name,
        agent=adk_agent,
        artifact_service=InMemoryArtifactService(),
        session_service=InMemorySessionService(),
        memory_service=InMemoryMemoryService()
    )

    # -------------------------
    # A2A Executor + Handler
    # -------------------------
    agent_executor = PlacesAgentExecutor(runner)
    request_handler = DefaultRequestHandler(
        agent_executor=agent_executor,
        task_store=InMemoryTaskStore()
    )

    server = A2AStarletteApplication(agent_card=agent_card, http_handler=request_handler)
    uvicorn.run(server.build(), host=host, port=port)

if __name__ == "__main__":
    main()
