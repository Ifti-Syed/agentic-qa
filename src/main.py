from fastapi import FastAPI, Query
from agent.agent import Agent
from models.response import FinalResponse

app = FastAPI(title="Agentic QA Service")

agent = Agent()

@app.get("/ask", response_model=FinalResponse)
async def ask(question: str = Query(..., description="User question")):
    return await agent.process(question)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)
