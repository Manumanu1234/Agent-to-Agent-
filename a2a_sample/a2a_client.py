from a2a.client import A2ACardResolver,A2AClient
from a2a.types import AgentCard,Message,MessageSendParams,Part,Role,SendMessageRequest,TextPart
import httpx
import uuid
import asyncio
import datetime
PUBLIC_AGENT_CARD_PATH="/.well-known/agent.json"
BASE_URL="http://localhost:10002"

async def main()->None:
    async with httpx.AsyncClient() as httpx_client:
        resolver=A2ACardResolver(
            httpx_client=httpx_client,
            base_url=BASE_URL
        )
        final_agent_card_to_use:AgentCard | None
        try:
            print("fetching ... public agent card ")
            public_card=await resolver.get_agent_card()
            print(public_card.model_dump_json(indent=2))
            final_agent_card_to_use=public_card
        except Exception as e:
            print("eror fetching card")
            raise RuntimeError("Failed to fetch")
        client=A2AClient(
            httpx_client=httpx_client,agent_card=final_agent_card_to_use
        )
        print("agent init")
        
        message_paylod=Message(
            role=Role.user,
            message_id=str(uuid.uuid4()),
            parts=[Part(root=TextPart(text=f"Check the availability of Karly agent for day after tommorow today  is {datetime.datetime.now()}"))]
        )
        request=SendMessageRequest(
            id=str(uuid.uuid4()),
            params=MessageSendParams(
                message=message_paylod
            )
        )
        print("sending request.................")
        response=await client.send_message(request)
        print("Response")
        print(response.model_dump_json(indent=5))
if __name__=="__main__":
    asyncio.run(main())