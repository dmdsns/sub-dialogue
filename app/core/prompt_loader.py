from pathlib import Path
from langchain.schema import SystemMessage, HumanMessage

def load_prompt(domain: str, params: dict) -> list:
    base = Path(__file__).parent.parent / f"domains/{domain}/prompts"
    system_prompt = (base / "system_prompt.md").read_text(encoding="utf-8")
    user_template = (base / "user_prompt.md").read_text(encoding="utf-8")
    user_prompt = user_template.format(**params)

    return [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]