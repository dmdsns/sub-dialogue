from fastapi import APIRouter
from app.domains.intent_confirm.schemas.intent_confirm import AgentRequest, AgentResponse
from app.domains.intent_confirm.services.intent_confirm import call_llm

router = APIRouter()

@router.post("/", response_model=AgentResponse)
def handle_agent(request: AgentRequest):
    return call_llm(
        bot_question=request.bot_question,
        user_input=request.user_input
    )