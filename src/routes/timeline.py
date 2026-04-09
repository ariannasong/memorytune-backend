from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from collections import defaultdict

from src.core.deps import get_db
from src.models.memory import Memory
from src.schemas.timeline import TimelineResponse

router = APIRouter(prefix="/patients/{patient_id}/timeline", tags=["Timeline"])


@router.get("/", response_model=TimelineResponse)
def get_timeline(patient_id: int, db: Session = Depends(get_db)):
    memories = (
        db.query(Memory)
        .filter(Memory.patient_id == patient_id)
        .all()
    )

    buckets = defaultdict(list)

    for m in memories:
        if m.year:
            decade = f"{(m.year // 10) * 10}s"
            buckets[decade].append(m.content)

    timeline = {}
    for decade, items in buckets.items():
        timeline[decade] = ", ".join(items[:3])

    return {
        "patient_id": patient_id,
        "timeline": timeline,
    }