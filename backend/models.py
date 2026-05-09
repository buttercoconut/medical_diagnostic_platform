from pydantic import BaseModel
from typing import Optional

class Patient(BaseModel):
    id: int
    name: str
    dob: str  # ISO date
    gender: str
    contact: Optional[str] = None

class ImageData(BaseModel):
    id: int
    patient_id: int
    modality: str
    file_path: str
    timestamp: str

class AnalysisResult(BaseModel):
    image_id: int
    diagnosis: str
    confidence: float
    notes: Optional[str] = None

class Report(BaseModel):
    id: int
    patient_id: int
    analysis_id: int
    content: str
    created_at: str
