from smolagents import InferenceClientModel , CodeAgent ,ToolCollection
from mcp.client.stdio import StdioServerParameters
from smolagents import LiteLLMModel
# This code demonstrates running your custom MCP with smol agents to get the proper output 
# model = InferenceClientModel()
model = LiteLLMModel(
    model_id="azure/gpt-4.1-mini",
    api_key="DfhiwhpbHpScokDatNFuxx8Zdc2kDymXkMnTyQXLmIzy3YYUSV2tJQQJ99BBACfhMk5XJ3w3AAABACOGncdL",
    api_version="2024-10-21",
    base_url="https://sbc-openai.openai.azure.com/",
)
server_params = StdioServerParameters(command="uv",args=["run","mcp_1.py"])

with ToolCollection.from_mcp(server_parameters=server_params,trust_remote_code=True) as tools:
    agent = CodeAgent(tools=[*tools.tools],model=model)
    agent.run("whats the weather in tokyo ?.")