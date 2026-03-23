from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class MedicalFile(Base):
    __tablename__ = "medical_files"
    
    id = Column(Integer, primary_key=True, index=True)
    file_url = Column(String, nullable=False)
    record_id = Column(Integer, ForeignKey("medical_records.id"), nullable=True)
    patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    record = relationship("MedicalRecord", backref="files")
    patient = relationship("User", backref="files")
