from ..chains.object_confirm import call_llm
from ..schemas.object_confirm import AgentResponse
from app.core.prompt_loader import load_prompt

def run_agent(text: str) -> AgentResponse:
    prompt = load_prompt("object_confirm/object_confirm_prompt.txt").format(user_input=text)
    result = call_llm(prompt)
    return AgentResponse(**result)