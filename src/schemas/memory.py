from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MemoryCreate(BaseModel):
    content: str
    year: Optional[int] = None


class MemoryResponse(BaseModel):
    id: int
    patient_id: int
    content: str
    year: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class TimelineMemory(BaseModel):
    id: int
    year: Optional[int]
    age: Optional[int]
    content: str
    created_at: datetime

    class Config:
        from_attributes = True