import logging 
import os
from a2a.server.apps import A2AStarletteApplication
import uvicorn
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities,AgentCard,AgentSkill
from agent_executor import SchedulingAgentExecuter


def main():
    host = "localhost"
    port = 10003
    try:
        capabilities = AgentCapabilities(streaming=True)
        skill1 = AgentSkill(
            id="meet_schedule",
            name="Create new Events in Calender",
            description="Create New Meetings,Events in Google Calender",
            tags=["scheduling", "calendar","meeting"],
            examples=["Create an event for tommorow 8pm..."],
        )
        skill2 = AgentSkill(
            id="meet_list",
            name="List All Events in Calender",
            description="List all Meetings,Events from Google Calender",
            tags=["list","meeting","events"],
            examples=["List all my events today in my calender"]
        )
        agent_card = AgentCard(
            name="Calender Agent",
            description="An agent that manages Google Calender for create new events, list etc...",
            url=f"http://{host}:{port}/",
            version="1.0.0",
            defaultInputModes=["text/plain"],
            defaultOutputModes=["text/plain"],
            capabilities=capabilities,
            skills=[skill2],
        )
        request_handler=DefaultRequestHandler(
            agent_executor=SchedulingAgentExecuter(),
            task_store=InMemoryTaskStore()
        )
        server=A2AStarletteApplication(
            agent_card=agent_card,
            http_handler=request_handler
        )
        uvicorn.run(server.build(), host=host, port=port)
    except Exception as e:
        logging.error("Error occur",e)
if __name__ == "__main__":
    main()