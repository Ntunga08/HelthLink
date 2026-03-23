from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MedicalFileResponse(BaseModel):
    id: int
    file_url: str
    record_id: Optional[int]
    patient_id: int
    uploaded_at: datetime
    
    class Config:
        from_attributes = True
