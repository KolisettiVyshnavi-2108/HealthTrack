
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SymptomCreate(BaseModel):
    """Validate incoming symptom data."""

    patient_id: str = Field(min_length=1, max_length=50)
    symptom_description: str = Field(min_length=1, max_length=500)
    severity: int = Field(strict=True, ge=1, le=10)

    @field_validator("patient_id", "symptom_description")
    @classmethod
    def validate_non_empty_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty.")

        return value


class SymptomResponse(BaseModel):
    """Define the symptom data returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    patient_id: str
    symptom_description: str
    severity: int
    timestamp: datetime
