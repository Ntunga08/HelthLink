from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.record import MedicalRecord
from app.models.user import User
from app.schemas.record import MedicalRecordCreate, MedicalRecordResponse
from app.utils.dependencies import get_current_user, require_doctor
from app.utils.blockchain import generate_record_hash, store_on_blockchain
from datetime import datetime

router = APIRouter(prefix="/records", tags=["Medical Records"])

@router.post("", response_model=MedicalRecordResponse, status_code=status.HTTP_201_CREATED)
def create_record(
    record_data: MedicalRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_doctor)
):
    patient = db.query(User).filter(User.id == record_data.patient_id).first()
    if not patient or patient.role != "patient":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    timestamp = datetime.utcnow()
    record_hash = generate_record_hash(
        record_data.patient_id,
        record_data.diagnosis,
        timestamp
    )
    
    new_record = MedicalRecord(
        patient_id=record_data.patient_id,
        doctor_id=current_user.id,
        diagnosis=record_data.diagnosis,
        prescription=record_data.prescription,
        notes=record_data.notes,
        created_at=timestamp,
        record_hash=record_hash
    )
    
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    
    store_on_blockchain(record_data.patient_id, record_hash, timestamp)
    
    return new_record

@router.get("/{patient_id}", response_model=List[MedicalRecordResponse])
def get_patient_records(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.id != patient_id and current_user.role != "doctor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view these records"
        )
    
    records = db.query(MedicalRecord).filter(MedicalRecord.patient_id == patient_id).all()
    return records
