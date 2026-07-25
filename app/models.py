from app.database import Base
from datetime import datetime
from sqlalchemy import Integer, String, Text, JSON, DateTime
from sqlalchemy.orm import mapped_column, Mapped

class Intake(Base):
    __tablename__= "intake"

    id: Mapped[int]=  mapped_column(Integer, primary_key=True)
    raw_text: Mapped[str]= mapped_column(Text)
    symptoms: Mapped[list]= mapped_column(JSON)
    urgency: Mapped[str| None]= mapped_column(String)
    suggested_specialty: Mapped[str| None] =mapped_column(String)
    red_flags: Mapped[list]=mapped_column(JSON)
    summary : Mapped[str| None] = mapped_column(Text)
    created_at:Mapped[datetime] =mapped_column(DateTime, default=datetime.utcnow)
