from pydantic import BaseModel
from datetime import datetime

class PatientCreate(BaseModel):
    name: str
    birth_year: int
    country: str

#tells fastapi what data comes in and goes out
class PatientResponse(BaseModel):
    id: int
    name: str
    birth_year: int
    country: str
    created_at: datetime

    class Config:
        from_attributes = True