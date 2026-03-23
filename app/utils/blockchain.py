import hashlib
from datetime import datetime

def generate_record_hash(patient_id: int, diagnosis: str, timestamp: datetime) -> str:
    """Generate a hash for blockchain storage"""
    data = f"{patient_id}:{diagnosis}:{timestamp.isoformat()}"
    return hashlib.sha256(data.encode()).hexdigest()

def store_on_blockchain(patient_id: int, record_hash: str, timestamp: datetime) -> dict:
    """Mock function for NEAR blockchain storage - implement in Phase 2"""
    return {
        "status": "mocked",
        "patient_id": patient_id,
        "record_hash": record_hash,
        "timestamp": timestamp.isoformat(),
        "message": "Blockchain integration pending"
    }
