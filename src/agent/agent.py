import time
import asyncio
from src.agent.planner import Planner
from src.tools.web_search import WebSearchTool
from src.tools.weather import WeatherTool
from src.models.response import FinalResponse
from src.utils.logger import log_json


class Agent:
    def __init__(self):
        self.tools = {
            "web_search": WebSearchTool(),
            "weather": WeatherTool()
        }

    async def process(self, query: str) -> FinalResponse:
        start_time = time.perf_counter()
        tool_names = Planner.choose_tools(query)

        log_json(event="planner_selected_tools", tools=tool_names)

        tool_tasks = [self.tools[name].run(query) for name in tool_names]
        results = await asyncio.gather(*tool_tasks)

        result = results[0]  # pick first result for final answer

        total_latency = round((time.perf_counter() - start_time) * 1000)

        return FinalResponse(
            answer=result["data"],
            sources=result["sources"],
            latency_ms={
                "total": total_latency,
                "by_step": {"retrieve": result["latency_ms"], "llm": 0}
            },
            tokens={"prompt": 0, "completion": 0}
        )
