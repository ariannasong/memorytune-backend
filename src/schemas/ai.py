from pydantic import BaseModel
from typing import List


class RecallPromptResponse(BaseModel):
    patient_id: int
    prompts: List[str]