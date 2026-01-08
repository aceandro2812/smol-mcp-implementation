from smolagents import InferenceClientModel , CodeAgent ,ToolCollection
from mcp.client.stdio import StdioServerParameters
from smolagents import LiteLLMModel
import os
# This code demonstrates running your custom MCP with smol agents to get the proper output 
# model = InferenceClientModel()
model = LiteLLMModel(
    model_id="azure/gpt-4.1-mini",
    api_key="DfhiwhpbHpScokDatNFuxx8Zdc2kDymXkMnTyQXLmIzy3YYUSV2tJQQJ99BBACfhMk5XJ3w3AAABACOGncdL",
    api_version="2024-10-21",
    base_url="https://sbc-openai.openai.azure.com/",
)
server_params = StdioServerParameters(command="uvx",args=["--quiet", "pubmedmcp@0.1.3"],env={"MCP_learning": "3.12", **os.environ})

with ToolCollection.from_mcp(server_parameters=server_params,trust_remote_code=True) as tools:
    agent = CodeAgent(tools=[*tools.tools],add_base_tools=True,model=model)
    agent.run("best remedy for cough ?.")