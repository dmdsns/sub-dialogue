from fastapi import APIRouter
from app.domains.intent_discovery.schemas.intent_discovery import AgentRequest, AgentResponse
from app.domains.intent_discovery.services.intent_discovery import run_agent

router = APIRouter()

@router.post("/intent-probe", response_model=AgentResponse)
def handle_agent(request: AgentRequest):
    return run_agent(request.utterance)