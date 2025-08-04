from pydantic import BaseModel

class AgentRequest(BaseModel):
    text: str

class AgentResponse(BaseModel):
    result: str