from a2a.server.tasks import InMemoryTaskStore
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.types import AgentCapabilities,AgentCard,AgentSkill
import uvicorn
from agent_executer import GreetingAgentExecuter
def main():
    skills=AgentSkill(
        id='hello world',
        name='greeting agent',
        description="Return a Greeting",
        tags=['greeting','hello','hey'],
        examples=['hey','hello','hi']
    )
    
    agent_card=AgentCard(
        name="Greeting Agent",
        description="A simple agent that return greeting",
        url="http://localhost:9999/",
        default_input_modes=['text'],
        default_output_modes=['text'],
        skills=[skills],
        version="1.0.0",
        capabilities=AgentCapabilities()
    )
    request_handler=DefaultRequestHandler(
        agent_executor=GreetingAgentExecuter(),
        task_store=InMemoryTaskStore()
    )
    server=A2AStarletteApplication(
        http_handler=request_handler,
        agent_card=agent_card
    )
    uvicorn.run(server.build(),host="0.0.0.0",port=9999)

if __name__=="__main__":
    main()