from ..chains.intent_discovery import call_llm
from ..schemas.intent_discovery import AgentResponse
from app.core.prompt_loader import load_prompt

def run_agent(text: str) -> AgentResponse:
    prompt = load_prompt("intent_discovery/intent_discovery_prompt.txt").format(user_input=text)
    result = call_llm(prompt)
    return AgentResponse(**result)