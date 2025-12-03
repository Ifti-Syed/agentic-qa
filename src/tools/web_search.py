import time
import httpx
from src.utils.http_client import client


class WebSearchTool:
    async def run(self, query: str):
        start = time.perf_counter()
        url = f"https://api.duckduckgo.com/?q={query}&format=json&no_html=1"

        response = await client.get(url)
        data = response.json()
        text = data.get("AbstractText") or "No relevant result found"

        return {
            "data": text,
            "sources": [{"name": "DuckDuckGo", "url": url}],
            "latency_ms": round((time.perf_counter() - start) * 1000)
        }
