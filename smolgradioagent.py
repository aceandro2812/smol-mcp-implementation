from smolagents import CodeAgent, ToolCollection
from smolagents import LiteLLMModel
from mcp.client.sse import sse_client
import asyncio

async def main():
    # Configure your model
    model = LiteLLMModel(
    model_id="azure/gpt-4.1-mini",
    api_key="DfhiwhpbHpScokDatNFuxx8Zdc2kDymXkMnTyQXLmIzy3YYUSV2tJQQJ99BBACfhMk5XJ3w3AAABACOGncdL",
    api_version="2024-10-21",
    base_url="https://sbc-openai.openai.azure.com/",
)
    
    # Create SSE client connection to MCP server
    async with sse_client("http://127.0.0.1:7860/gradio_api/mcp/sse") as client:
        # Create tool collection from MCP server
        async with ToolCollection.from_mcp(
            server_parameters=client, 
            trust_remote_code=True
        ) as tools:
            # Create agent with tools
            agent = CodeAgent(tools=list(tools.tools), model=model)
            
            # Run the agent
            result = await agent.arun("Find out how many times letter l appears in hello?")
            print(result)

# Run the async function
if __name__ == "__main__":
    asyncio.run(main())
    