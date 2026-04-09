from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.core.deps import get_db
from src.models.patient import Patient
from src.models.memory import Memory
from src.services.ai_service import generate_memory_prompt

router = APIRouter(prefix="/ai", tags=["AI"])


@router.get("/memory-prompt/{patient_id}")
def get_memory_prompt(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    memories = (
        db.query(Memory)
        .filter(Memory.patient_id == patient_id)
        .order_by(Memory.created_at.asc())
        .all()
    )

    if not memories:
        raise HTTPException(status_code=400, detail="No memories available")

    memory_texts = [m.content for m in memories]

    prompt = generate_memory_prompt(
        patient_name=patient.name,
        memories=memory_texts
    )

    return {
        "patient_id": patient_id,
        "prompt": prompt
    }