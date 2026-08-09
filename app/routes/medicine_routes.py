from fastapi import APIRouter, Query, status

from app.schemas.medicine_schema import (
    MedicineCreate,
    MedicineUpdate,
    MedicinePatch
)
from app.services.medicine_service import MedicineService

router = APIRouter(
    prefix="/medicines",
    tags=["Medicines"]
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED
)
def create_medicine(medicine: MedicineCreate):
    return MedicineService.create_medicine(medicine)


@router.get("")
def get_medicines(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    return MedicineService.get_medicines(page, limit)


@router.get("/{medicine_id}")
def get_medicine(medicine_id: str):
    return MedicineService.get_medicine_by_id(medicine_id)


@router.put("/{medicine_id}")
def update_medicine(
    medicine_id: str,
    medicine: MedicineUpdate
):
    return MedicineService.update_medicine(
        medicine_id,
        medicine
    )

@router.patch("/{medicine_id}")
def patch_medicine(
    medicine_id: str,
    medicine: MedicinePatch
):
    return MedicineService.patch_medicine(
        medicine_id,
        medicine
    )

@router.delete("/{medicine_id}")
def delete_medicine(medicine_id: str):
    return MedicineService.delete_medicine(medicine_id)           