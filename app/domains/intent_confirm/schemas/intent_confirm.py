from pydantic import BaseModel

class AgentRequest(BaseModel):
    bot_question: str
    user_input: str
    
class AgentResponse(BaseModel):
    result: str  # '긍정' | '부정' | '모호'