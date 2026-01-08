from smolagents import ToolCollection
from mcp.client.stdio import StdioServerParameters

server_params = StdioServerParameters(command="uv", args=["run", "mcp_1.py"])

with ToolCollection.from_mcp(server_parameters=server_params, trust_remote_code=True) as tools:
    print("\n".join(f"{tool.name}: {tool.description}" for tool in tools.tools))

