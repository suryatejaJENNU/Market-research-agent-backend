from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from market_research_agent import run_research_agent

app = FastAPI()

# ALLOW FRONTEND
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # OR ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ResearchRequest(BaseModel):
    brief: str

@app.post("/api/research")
def run_agent(req: ResearchRequest):
    return run_research_agent(req.brief)
