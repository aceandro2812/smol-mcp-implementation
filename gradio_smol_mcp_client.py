import gradio as gr 
from mcp.client.stdio import StdioServerParameters
from smolagents import InferenceClientModel , CodeAgent , ToolCollection
from smolagents.mcp_client import MCPClient
from smolagents import LiteLLMModel

try:
    mcp_client = MCPClient(
    {"url":"https://jatin096-sentiment-analysismcp-gradio.hf.space/gradio_api/mcp/sse"}
    )

    tools = mcp_client.get_tools()

    model = LiteLLMModel(
        model_id="azure/gpt-4.1-mini",
        api_key="DfhiwhpbHpScokDatNFuxx8Zdc2kDymXkMnTyQXLmIzy3YYUSV2tJQQJ99BBACfhMk5XJ3w3AAABACOGncdL",
        api_version="2024-10-21",
        base_url="https://sbc-openai.openai.azure.com/",
    )

    agent = CodeAgent(tools=[*tools],model=model)

    demo = gr.ChatInterface(
        fn= lambda message , history: str(agent.run(message)),
        examples=[" PRIME NUMBER OF 89"],
        title="Agent with MCP",
        description="This is a simple smolagents code agent that has MCP access to sentment analyzers",
        # messages=[],
    )
    demo.launch()
finally:
    mcp_client.disconnect()
    
