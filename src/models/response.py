from pydantic import BaseModel
from typing import List, Dict

class Source(BaseModel):
    name: str
    url: str

class FinalResponse(BaseModel):
    answer: str
    sources: List[Source]
    latency_ms: Dict
    tokens: Dict
