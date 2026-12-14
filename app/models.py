
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer, String

from app.database import Base


class SymptomLog(Base):
    """
    Database model for storing patient symptom records.
    """

    __tablename__ = "symptom_logs"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(String(50), nullable=False, index=True)

    symptom_description = Column(String(500), nullable=False)

    severity = Column(Integer, nullable=False)

    timestamp = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
