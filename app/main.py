from typing import Annotated

from fastapi import FastAPI, HTTPException, Depends
from app.database import get_db, engine
from app.agent import analyze_intake
from app.models import Intake, Base
from app.schemas import IntakeRequest, IntakeResponse, IntakeList
from sqlalchemy.orm import Session
from sqlalchemy import select


def create_db_and_tables():
    Base.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]


app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/intake")
def create_intake(intake :IntakeRequest, session: SessionDep) -> IntakeResponse:
    result = analyze_intake(intake.raw_text)
    db_intake = Intake(
    raw_text=intake.raw_text,
    symptoms=result["symptoms"],
    urgency=result["urgency"],
    suggested_specialty=result["suggested_specialty"],
    red_flags=result["red_flags"],
    summary=result["summary"]
    )
    session.add(db_intake)
    session.commit()
    session.refresh(db_intake)
    return db_intake

@app.get("/intake/{id}")
def read_intake(id: int, session: SessionDep) -> IntakeResponse:
    intake = session.get(Intake, id)
    if intake is None:
        raise HTTPException(status_code=404, detail="Intake not found")
    return intake



@app.get("/intakes")
def read_intakes(session: SessionDep) -> IntakeList:
    intakes = session.execute(select(Intake)).scalars().all()
    return IntakeList(total=len(intakes), items=intakes)
