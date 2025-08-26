import os
# from langchain.chat_models import ChatOpenAI
from langchain_community.chat_models import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()  

def invoke_llm(messages: list) -> str:
    model = ChatOpenAI(model_name="gpt-4", temperature=0)
    response = model.invoke(messages)
    return response.content.strip()