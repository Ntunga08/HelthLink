from pydantic import BaseModel
from typing import Optional

class PatientProfileCreate(BaseModel):
    age: Optional[int] = None
    blood_group: Optional[str] = None
    allergies: Optional[str] = None

class PatientProfileUpdate(BaseModel):
    age: Optional[int] = None
    blood_group: Optional[str] = None
    allergies: Optional[str] = None

class PatientProfileResponse(BaseModel):
    id: int
    user_id: int
    age: Optional[int]
    blood_group: Optional[str]
    allergies: Optional[str]
    
    class Config:
        from_attributes = True
