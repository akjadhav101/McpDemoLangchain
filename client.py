from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathServer.py"],
                "transport":"stdio"
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable-http"
            }
        }
    )

    import os
    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3.8-27b")
    agent = create_react_agent(model, tools)

    result = await agent.ainvoke(
        {"messages":[
            {"role":"user","content":"What is the value of (2*3) /2 +5"}
        ]}
    )
    print("math response:", result["messages"][-1].content)

    result = await agent.ainvoke(
        {"messages":[
            {"role":"user","content":"What is the weather in Tokyo?"}
        ]}
    )
    print("weather response:", result["messages"][-1].content)

asyncio.run(main())