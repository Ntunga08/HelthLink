from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import Optional
import os
import shutil
from pathlib import Path
from app.database import get_db
from app.models.file import MedicalFile
from app.models.user import User
from app.schemas.file import MedicalFileResponse
from app.utils.dependencies import get_current_user
from app.config import settings

router = APIRouter(prefix="/files", tags=["Medical Files"])

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".dcm"}

@router.post("/upload", response_model=MedicalFileResponse, status_code=status.HTTP_201_CREATED)
async def upload_file(
    file: UploadFile = File(...),
    patient_id: int = Form(...),
    record_id: Optional[int] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "doctor" and current_user.id != patient_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to upload files for this patient"
        )
    
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = upload_dir / f"{patient_id}_{file.filename}"
    
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    medical_file = MedicalFile(
        file_url=str(file_path),
        record_id=record_id,
        patient_id=patient_id
    )
    
    db.add(medical_file)
    db.commit()
    db.refresh(medical_file)
    
    return medical_file
