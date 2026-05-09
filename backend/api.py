from fastapi import APIRouter, Depends, HTTPException
from typing import List
from .models import Patient, ImageData, AnalysisResult, Report

router = APIRouter()

# In-memory stores for demo purposes
patients: List[Patient] = []
images: List[ImageData] = []
analysis_results: List[AnalysisResult] = []
reports: List[Report] = []

@router.post("/patients", response_model=Patient)
async def create_patient(patient: Patient):
    patients.append(patient)
    return patient

@router.get("/patients", response_model=List[Patient])
async def list_patients():
    return patients

@router.post("/images", response_model=ImageData)
async def upload_image(image: ImageData):
    images.append(image)
    return image

@router.get("/images", response_model=List[ImageData])
async def list_images():
    return images

@router.post("/analysis", response_model=AnalysisResult)
async def analyze_image(image_id: int):
    # Dummy analysis logic
    result = AnalysisResult(
        image_id=image_id,
        diagnosis="Normal",
        confidence=0.98,
        notes="No abnormalities detected."
    )
    analysis_results.append(result)
    return result

@router.post("/reports", response_model=Report)
async def create_report(report: Report):
    reports.append(report)
    return report

@router.get("/reports", response_model=List[Report])
async def list_reports():
    return reports
