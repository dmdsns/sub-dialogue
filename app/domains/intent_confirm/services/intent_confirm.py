from ..schemas.intent_confirm import AgentResponse
from app.core.prompt_loader import load_prompt
from app.domains.intent_confirm.chains.intent_confirm import invoke_llm

def call_llm(bot_question: str, user_input: str) -> dict:
    messages = load_prompt("intent_confirm", {
        "bot_question": bot_question,
        "user_input": user_input
    })
    result = invoke_llm(messages)
    return {"result": result}