from pydantic import BaseModel, ConfigDict
from datetime import datetime

class IntakeRequest(BaseModel):
    raw_text: str

class IntakeResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    id: int
    raw_text: str
    symptoms: list[str]
    urgency: str| None
    suggested_specialty: str| None
    red_flags: list[str]
    summary: str| None
    created_at: datetime

class IntakeList(BaseModel):
    total: int
    items: list[IntakeResponse]
