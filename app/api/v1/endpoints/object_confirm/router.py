from fastapi import APIRouter
from app.domains.object_confirm.schemas.object_confirm import AgentRequest, AgentResponse
from app.domains.object_confirm.services.object_confirm import run_agent

router = APIRouter()

@router.post("/", response_model=AgentResponse)
def handle_agent(request: AgentRequest):
    return run_agent(request.text)