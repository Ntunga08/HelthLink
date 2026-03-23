from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MedicalRecordCreate(BaseModel):
    patient_id: int
    diagnosis: str
    prescription: Optional[str] = None
    notes: Optional[str] = None

class MedicalRecordResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    diagnosis: str
    prescription: Optional[str]
    notes: Optional[str]
    created_at: datetime
    record_hash: Optional[str]
    
    class Config:
        from_attributes = True
