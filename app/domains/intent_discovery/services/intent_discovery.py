from ..chains.intent_discovery import call_llm, generate_probe_question
from ..schemas.intent_discovery import AgentResponse
from app.core.prompt_loader import load_prompt
from openai import OpenAI
import redis
import os
from dotenv import load_dotenv
import numpy as np

load_dotenv()  

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
redis_client = redis.Redis(host="localhost", port=6379, decode_responses=False)

def get_embedding(utterance: str) -> np.ndarray:
    response = client.embeddings.create(
        input=[utterance],
        model="text-embedding-3-small"
    )
    return np.array(response.data[0].embedding, dtype=np.float32)

def run_agent(utterance: str) -> AgentResponse:
    embedding = get_embedding(utterance)
    print(len(embedding))
    embedding_bytes = embedding.tobytes()

    # 2. Redis 벡터 검색
    # query = [
    #     "FT.SEARCH",
    #     "probe_index",
    #     "*=>[KNN 1 @embedding $vec_param AS score]",
    #     "PARAMS", "2", "vec_param", embedding_bytes,
    #     "RETURN", "2", "probe_question", "score",
    #     "DIALECT", "2"
    # ]
    query = [
        "FT.SEARCH",
        "probe_index",
        "*=>[KNN 1 @embedding $vec AS vector_score]",
        "PARAMS", "2", "vec", embedding_bytes,
        "RETURN", "3", "probe_question", "vector_score", "__embedding_score__",
        "SORTBY", "vector_score",
        "DIALECT", "2"
    ]


    result = redis_client.execute_command(*query)
    print(111)
    print(result)
    # 3. 결과 응답 처리
    if len(result) >= 3:
        # result[2]에 필드-값 리스트 존재
        field_list = result[2]  # [b'probe_question', b'...']
        # 리스트 → 딕셔너리로 변환
        field_dict = {
            field_list[i].decode("utf-8"): field_list[i + 1].decode("utf-8")
            for i in range(0, len(field_list), 2)
        }
        score_str = field_dict.get("vector_score", "1.0")
        print(score_str)
        score = float(score_str)        
        print(score)
        probe_question = field_dict.get("probe_question")
        if score > 0.6:  # ← 유사하지 않다고 판단
            question = generate_probe_question(utterance)
        else:
            question = probe_question

    else:
        question = generate_probe_question(utterance)

    return AgentResponse(probe_question=question)

