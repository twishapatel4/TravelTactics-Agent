import logging
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import Part, TextPart
from google.adk import Runner
from a2a.utils.errors import ServerError, UnsupportedOperationError

logger = logging.getLogger(__name__)

class PlacesAgentExecutor(AgentExecutor):
    """A2A Agent Executor to handle requests from the main agent"""
    
    def __init__(self, runner: Runner):
        self.runner = runner
    
    async def execute(self, context: RequestContext, event_queue: EventQueue):
        if not context.message:
            raise ValueError("RequestContext must have a message")

        updater = TaskUpdater(event_queue, context.task_id, context.context_id)
        updater.start_work()
        
        user_input = " ".join([part.text for part in context.message.parts if part.text])
        
        async for event in self.runner.run_async(
            session_id=context.context_id,
            user_id="places_agent",
            new_message=user_input
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    result_text = event.content.parts[0].text
                else:
                    result_text = "No result"
                updater.add_artifact([Part(root=TextPart(text=result_text))])
                updater.complete()
                break
    
    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise ServerError(UnsupportedOperationError())
