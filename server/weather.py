from typing import Any
from mcp.server.fastmcp import FastMCP
import httpx

# Intialize FastMCP server
mcp = FastMCP("weather")

News_API_KEY = "https://api.weather.gov"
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

