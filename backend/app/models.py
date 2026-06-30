from sqlalchemy import Column, Integer, Text, String, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(Text)
    content = Column(Text)
    insurance_type = Column(String)
    score = Column(Integer)
    ai_summary = Column(Text)
    status_text = Column(String, default="new")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # id	source	content	insurance_type	score	ai_summary	status_text	created_at