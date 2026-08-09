from fastapi import APIRouter, Query, status

from app.schemas.patient_schema import (
    PatientCreate,
    PatientUpdate,
    PatientPatch
)
from app.services.patient_service import PatientService

router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED
)
def create_patient(patient: PatientCreate):
    return PatientService.create_patient(patient)


@router.get("")
def get_patients(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    return PatientService.get_patients(page, limit)


@router.get("/{patient_id}")
def get_patient(patient_id: str):
    return PatientService.get_patient_by_id(patient_id)


@router.put("/{patient_id}")
def update_patient(
    patient_id: str,
    patient: PatientUpdate
):
    return PatientService.update_patient(
        patient_id,
        patient
    )


@router.patch("/{patient_id}")
def patch_patient(
    patient_id: str,
    patient: PatientPatch
):
    return PatientService.patch_patient(
        patient_id,
        patient
    )


@router.delete("/{patient_id}")
def delete_patient(patient_id: str):
    return PatientService.delete_patient(
        patient_id
    )