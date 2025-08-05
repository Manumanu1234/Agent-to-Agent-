from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from mcp import StdioServerParameters, ClientSession
from mcp.client.stdio import stdio_client
from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_mcp_adapters.tools import load_mcp_tools
import os
import datetime
load_dotenv()
CLIENT_ID=os.getenv("GOOGLE_CLIENT_ID")
CLIENT_SECRET=os.getenv("GOOGLE_CLIENT_SECRET")
GROQ_API=os.getenv("GROQ_API_KEY")
async def run_agent(message: str) -> None:
    mcp_tools_calender = StdioServerParameters(
            command="npx",
            args=["@gongrzhe/server-calendar-mcp"],
            env={
                "GOOGLE_CLIENT_ID": CLIENT_ID,
                "GOOGLE_CLIENT_SECRET": CLIENT_SECRET,
                "GOOGLE_REFRESH_TOKEN": "1//0g-zZVgQ9vKQ7CgYIARAAGBASNwF-L9IrRHtUVG2KlGoVpHsuXOsp2tcLS5s4KdEbTk0gvjmBFXJEfmUvDLkcoBnnAjquSU8rXNU",
            },
        )

    async with stdio_client(mcp_tools_calender) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            llm = ChatGroq(
                model="qwen/qwen3-32b",
                temperature=0,
                api_key=GROQ_API
            )
            
            custom_prompt = PromptTemplate.from_template(
                """You are a helpful assistant that works calenders Todays Date is: 05-08-2025  And timezone is Asia/Kolkata User input is : {input}
            {agent_scratchpad}"""
            )
            agent = AgentExecutor(
                agent=create_tool_calling_agent(llm=llm, tools=tools, prompt=custom_prompt),
                tools=tools,
                verbose=True
            )

            data = {
                "input": message
            }

            res=await agent.ainvoke(data)
            print("Done")
            end_time = datetime.datetime.now()
            print("End time:", end_time)
            return res


class SchedulingAgent:
    def __init__(self):
        pass
    async def AgentCall(self,input):
        try:
            res=await run_agent(input)
            print(res['output'])
            return res['output']
        except RuntimeError as e:
            if "Event loop is closed" in str(e):
                print("No problem: Event loop was already closed.")
            else:
                raise
