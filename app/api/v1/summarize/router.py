from fastapi import APIRouter
from app.domains.summarize.schemas.summarize import AgentRequest, AgentResponse
from app.domains.summarize.services.summarize import run_agent

router = APIRouter()

@router.post("/", response_model=AgentResponse)
def handle_agent(request: AgentRequest):
    return run_agent(request.text)