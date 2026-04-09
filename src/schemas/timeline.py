from pydantic import BaseModel
from typing import Dict


class TimelineResponse(BaseModel):
    patient_id: int
    timeline: Dict[str, str]