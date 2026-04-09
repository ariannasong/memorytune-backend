from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.core.deps import get_db
from src.models.memory import Memory
from src.models.patient import Patient
from src.schemas.memory import MemoryCreate, MemoryResponse

router = APIRouter(prefix="/patients/{patient_id}/memories", tags=["Memories"])


@router.post("/", response_model=MemoryResponse)
def create_memory(patient_id: int, memory: MemoryCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    new_memory = Memory(
        patient_id=patient_id,
        content=memory.content,
        year=memory.year,
    )

    db.add(new_memory)
    db.commit()
    db.refresh(new_memory)
    return new_memory

@router.get("/", response_model=list[MemoryResponse])
def get_memories(
        patient_id: int,
        db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return (
        db.query(Memory)
        .filter(Memory.patient_id == patient_id)
        .order_by(Memory.year.asc())
        .all()
    )

@router.get("/timeline")
def get_timeline(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    memories = (
        db.query(Memory)
        .filter(Memory.patient_id == patient_id)
        .order_by(Memory.year.asc())
        .all()
    )

    timeline = {}

    for memory in memories:
        if memory.year:
            age = memory.year - patient.birth_year
            decade = f"{(age // 10) * 10}s"
        else:
            age = None
            decade = "unknown"

        timeline.setdefault(decade, []).append({
            "id": memory.id,
            "year": memory.year,
            "age": age,
            "content": memory.content,
            "created_at": memory.created_at
        })

    return {
        "patient": {
            "id": patient.id,
            "name": patient.name,
            "birth_year": patient.birth_year
        },
        "timeline": timeline
    }

@router.get("/search", response_model=list[MemoryResponse])
def search_memories(
        patient_id: int,
        q: str | None = None,
        year: int | None = None,
        db: Session = Depends(get_db),
):
    query = db.query(Memory).filter(Memory.patient_id == patient_id)

    if q:
        query = query.filter(Memory.content.ilike(f"%{q}%"))

    if year:
        query = query.filter(Memory.year == year)

    return query.order_by(Memory.created_at.desc()).all()