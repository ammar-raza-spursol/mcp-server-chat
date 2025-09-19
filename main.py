import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

load_dotenv()

app = FastAPI()

# global variables
client = None
tools = []
agent = None

@app.on_event("startup")
async def startup_event():
    global client, tools, agent
    try:
        client = MultiServerMCPClient(
            {
                
               
             "mcp-atlassian": {
            "command": "docker",
            "args": [
        "run",
        "-i",
        "--rm",
        "-e", "CONFLUENCE_URL",
        "-e", "CONFLUENCE_USERNAME",
        "-e", "CONFLUENCE_API_TOKEN",
        "-e", "JIRA_URL",
        "-e", "JIRA_USERNAME",
        "-e", "JIRA_API_TOKEN",
        "ghcr.io/sooperset/mcp-atlassian:latest"
      ],
            "env": {
                "CONFLUENCE_URL": os.getenv("CONFLUENCE_URL"),
        "CONFLUENCE_USERNAME": os.getenv("CONFLUENCE_USERNAME"),
        "CONFLUENCE_API_TOKEN": os.getenv("CONFLUENCE_API_TOKEN"),
        "JIRA_URL": os.getenv("JIRA_URL"),
        "JIRA_USERNAME": os.getenv("JIRA_USERNAME"),
        "JIRA_API_TOKEN": os.getenv("JIRA_API_TOKEN")
            },
            "transport": "stdio",
        },

        "mcp-notion": {
    "command": "docker",
    "args": [
        "run",
        "-i",
        "--rm",
        "-e", "OPENAPI_MCP_HEADERS",
        "mcp/notion"
    ],
    "env": {
        "OPENAPI_MCP_HEADERS": os.getenv("OPENAPI_MCP_HEADERS")
        # e.g., '{"Authorization":"Bearer ntn_XXXX...","Notion-Version":"2022-06-28"}'
    },
    "transport": "stdio",
}

                
            }
        )

        tools = await client.get_tools()
        agent = create_react_agent('gpt-4o', tools=tools)
        print(f"Successfully initialized with {len(tools)} tools")
    except Exception as ex:
        print(ex)


class ChatInput(BaseModel):
    message: str

class ChatOutput(BaseModel):
    response: str

@app.post("/chat", response_model=ChatOutput)
async def chat_endpoint(chat_input: ChatInput):
    try:
        response = await agent.ainvoke(
            {"messages": [HumanMessage(content=chat_input.message)]}
        )
        ai_response_message = response["messages"][-1].content
        print(f"AI message {ai_response_message}")

        return ChatOutput(response=ai_response_message)
    except Exception as ex:
        print(f"Error: {ex}")
        return ChatOutput(response=f"Sorry, I encountered an error: {str(ex)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)