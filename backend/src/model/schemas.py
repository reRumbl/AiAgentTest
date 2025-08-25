from pydantic import BaseModel


class EvaluateRequest(BaseModel):
    text: str
    

class EvaluateResponse(BaseModel):
    sentiment: str
    recommendation: str
