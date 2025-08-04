from ..chains.summarize import call_llm
from ..schemas.summarize import AgentResponse
from app.core.prompt_loader import load_prompt

def run_agent(text: str) -> AgentResponse:
    prompt = load_prompt("summarize/summarize_prompt.txt").format(user_input=text)
    result = call_llm(prompt)
    return AgentResponse(**result)