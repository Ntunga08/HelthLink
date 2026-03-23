from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.patient import PatientProfile
from app.models.user import User
from app.schemas.patient import PatientProfileCreate, PatientProfileUpdate, PatientProfileResponse
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/profiles", tags=["Patient Profiles"])

@router.get("/{user_id}", response_model=PatientProfileResponse)
def get_profile(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    profile = db.query(PatientProfile).filter(PatientProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found"
        )
    return profile

@router.put("/{user_id}", response_model=PatientProfileResponse)
def update_profile(
    user_id: int,
    profile_data: PatientProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.id != user_id and current_user.role != "doctor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this profile"
        )
    
    profile = db.query(PatientProfile).filter(PatientProfile.user_id == user_id).first()
    
    if not profile:
        profile = PatientProfile(user_id=user_id)
        db.add(profile)
    
    for key, value in profile_data.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)
    
    db.commit()
    db.refresh(profile)
    return profile
