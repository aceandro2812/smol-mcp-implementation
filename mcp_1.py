from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather service")

@mcp.tool()
def get_weather(location: str) -> str:
    """Get the current weather for a given location."""
    return f"Current weather in {location}: Sunny, 25°C"


@mcp.resource("weather://{location}")
def weather_resource(location: str) -> str:
    """Provide weather data as a resource ."""
    return {"location": location, "weather": "Sunny", "temperature": "25°C"}

@mcp.prompt()
def weather_report(location: str) -> str:
    """Create a weather report prompt."""
    return f""" You are a weather reporter. Provide a detailed weather report for {location}."""

if __name__ == "__main__":
    mcp.run()
    # mcp.run(port=8000)  # Uncomment to run on a specific port
    # mcp.run(host="0.0.0.0")

