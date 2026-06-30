from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app.models import Base, Lead
from app.schemas import LeadCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Insure-AI Backend is running"}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/lead")
def create_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db)
):

    new_lead = Lead(
        source=lead.source,
        content=lead.content,
        insurance_type="Pending AI Analysis",
        score=0,
        ai_summary="Waiting for processing",
        status_text="new"        
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    return {
        "message": "Lead created successfully",
        "id": new_lead.id
    }

@app.get("/leads")
def get_leads(
    db: Session = Depends(get_db)
):
    leads = db.query(Lead).all()

    return leads

@app.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db)
):

    total_leads = db.query(Lead).count()

    hot_leads = db.query(Lead).filter(
        Lead.intent_score >= 80
    ).count()

    return {
        "total_leads": total_leads,
        "hot_leads": hot_leads
    }

