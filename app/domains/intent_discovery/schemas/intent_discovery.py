from pydantic import BaseModel

class AgentRequest(BaseModel):
    utterance: str

class AgentResponse(BaseModel):
    probe_question: str