from fastapi import FastAPI
from agent import Agent02
app = FastAPI(title="Fitness-Coach-Evolver")
agent = Agent02()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
