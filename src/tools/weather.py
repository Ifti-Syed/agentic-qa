import time
from datetime import datetime

class WeatherTool:
    async def run(self, query: str):
        start = time.perf_counter()

        dummy = f"Weather is clear, 25°C at {datetime.utcnow()}"

        return {
            "data": dummy,
            "sources": [{"name": "DummyWeather", "url": "local"}],
            "latency_ms": round((time.perf_counter() - start) * 1000)
        }
