# from langchain.chat_models import ChatOpenAI
# from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOpenAI

from langchain.schema import SystemMessage, HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()  # .env 파일 로드

def call_llm(prompt: str) -> dict:
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"result": response["choices"][0]["message"]["content"]}


def generate_probe_question(user_input: str) -> str:
    model = ChatOpenAI(model_name="gpt-4", temperature=0.5)


    system_prompt = (
        "너는 고객상담 보이스봇의 탐침 대화 엔진이야. "
        "고객의 발화가 모호한 경우, 적절한 선택지를 유도하거나 구체적인 질문을 던져줘."
    )

    user_prompt = f"사용자 발화: \"{user_input}\"\n탐침 질문 한 문장을 생성해줘."

    response = model.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])

    return response.content.strip()