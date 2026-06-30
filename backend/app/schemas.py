from pydantic import BaseModel
from typing import Optional

class LeadCreate(BaseModel):
    source: str
    content: str


class LeadResponse(BaseModel):
    id: int
    source: str
    content: str
    insurance_type: Optional[str] = None
    score: Optional[int] = None
    ai_summary: Optional[str] = None
    status_text: Optional[str] = None

    class Config:
        from_attributes = True
    
    # id	source	content	insurance_type	score	ai_summary	status_text	created_at