from a2a.server.agent_execution import AgentExecutor,RequestContext
from a2a.types import Part,TextPart,InternalError,InvalidParamsError,UnsupportedOperationError
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater

from a2a.utils.errors import ServerError
from agent import SchedulingAgent

class SchedulingAgentExecuter(AgentExecutor):
    def __init__(self):
        self.agent=SchedulingAgent()
    
    async def execute(self, context:RequestContext, event_queue:EventQueue):
        if not context.task_id or not context.context_id:
            raise ValueError("RequestContext must have task_id and context_id")
        if not context.message:
            raise ValueError("RequestContext must have a message")
        updater=TaskUpdater(event_queue,context.task_id,context.context_id)
        if not context.current_task:
           await updater.submit()
        await updater.start_work()
        query=context.get_user_input()
        print("************************************************************************")
        print(query)
        print("**************************************************************************")
        try:
            result =await self.agent.AgentCall(query)
            print(f"Final Result ===> {result}")
        except Exception as e:
            print(f"Error invoking agent: {e}")
            raise ServerError(error=InternalError()) from e
        parts=[Part(root=TextPart(text=result))]
        await updater.add_artifact(parts)
        await updater.complete()
        
    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Handles task cancellation."""
        raise ServerError(error=UnsupportedOperationError())