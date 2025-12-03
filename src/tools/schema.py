from pydantic import BaseModel
from typing import List, Optional

# Input schema for tools
class ToolInput(BaseModel):
    query: str

# Output structure expected from tools
class ToolOutput(BaseModel):
    data: str
    sources: List[dict]
    latency_ms: int
