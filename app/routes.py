
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import SymptomLog
from app.schemas import SymptomCreate, SymptomResponse

router = APIRouter()


@router.post(
    "/symptoms",
    response_model=SymptomResponse,
    status_code=status.HTTP_201_CREATED
)
def create_symptom(
    symptom: SymptomCreate,
    db: Session = Depends(get_db)
):
    """Create a new symptom record."""

    new_symptom = SymptomLog(
        patient_id=symptom.patient_id,
        symptom_description=symptom.symptom_description,
        severity=symptom.severity
    )

    db.add(new_symptom)
    db.commit()
    db.refresh(new_symptom)

    return new_symptom


@router.get(
    "/symptoms/{patient_id}",
    response_model=list[SymptomResponse]
)
def get_patient_symptoms(
    patient_id: str,
    db: Session = Depends(get_db)
):
    """Retrieve all symptom records for a patient."""

    patient_id = patient_id.strip()

    if not patient_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Patient ID cannot be empty."
        )

    symptoms = (
        db.query(SymptomLog)
        .filter(SymptomLog.patient_id == patient_id)
        .order_by(
            SymptomLog.timestamp.asc(),
            SymptomLog.id.asc()
        )
        .all()
    )

    return symptoms
