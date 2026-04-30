from typing import Any
from mcp.server.fastmcp import FastMCP
import httpx

# Intialize FastMCP server
mcp = FastMCP("weather")

NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "my-weather-app/1.0"

async def get_weather(url: str) -> dict[str, Any]:

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/geo+json"
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

def format_alerts(feature: dict) -> str:
    """Format a weather alert feature into a string."""
    props = feature["properties"]
    return f"""
         Event: {props.get('event', 'Unknown')}
         Area: {props.get('areaDesc', 'Unknown')}
         Severity: {props.get('severity', 'Unknown')}
         Description: {props.get('description', 'Unknown')}
         Instructions: {props.get('instruction', 'No instructions provided')}
         """

@mcp.tool()
async def get_alerts(state: str) -> str:
    """Get weather alerts for a given state."""
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    data = await get_weather(url)

    if not data or "features" not in data:
        return "No alerts found for the given state."

    if not data["features"]:
        return "No active alerts for this state."

    alerts = [format_alerts(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)

@mcp.resource("echo://{message}")
def echo(message: str) -> str:
    """Echo a message."""
    return f"Resource echo: {message}"

