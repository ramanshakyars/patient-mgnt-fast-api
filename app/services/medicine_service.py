from datetime import datetime
from fastapi import HTTPException

from app.models.medicine_model import MedicineModel
from app.repository.medicine_repository import MedicineRepository
from app.utils.response import success_response


def medicine_serializer(medicine):
    if medicine and "_id" in medicine:
        medicine["id"] = str(medicine["_id"])
        del medicine["_id"]
    return medicine


class MedicineService:

    @staticmethod
    def create_medicine(medicine):
        raw_data = medicine.model_dump() if hasattr(medicine, "model_dump") else medicine
        medicine_data = MedicineModel.create_medicine(raw_data)
        medicine_id = MedicineRepository.create(medicine_data)
        return success_response(
            "Medicine Created Successfully",
            {"id": medicine_id}
        )

    @staticmethod
    def get_medicines(page: int = 1, limit: int = 10):
        skip = (page - 1) * limit
        medicines = MedicineRepository.get_all(skip, limit)
        total = MedicineRepository.count()
        medicine_list = [medicine_serializer(m) for m in medicines]
        return success_response(
            "Medicines fetched successfully",
            {
                "page": page,
                "limit": limit,
                "total": total,
                "medicines": medicine_list
            }
        )

    @staticmethod
    def get_medicine_by_id(medicine_id: str):
        medicine = MedicineRepository.get_by_id(medicine_id)
        if not medicine:
            raise HTTPException(status_code=404, detail="Medicine Not Found")
        return success_response(
            "Medicine fetched successfully",
            medicine_serializer(medicine)
        )

    @staticmethod
    def update_medicine(medicine_id: str, medicine):
        existing = MedicineRepository.get_by_id(medicine_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Medicine Not Found")

        raw_data = medicine.model_dump() if hasattr(medicine, "model_dump") else medicine
        raw_data["updated_at"] = datetime.utcnow()

        MedicineRepository.update(medicine_id, raw_data)
        return success_response("Medicine updated successfully")

    @staticmethod
    def patch_medicine(medicine_id: str, medicine):
        existing = MedicineRepository.get_by_id(medicine_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Medicine Not Found")

        raw_data = medicine.model_dump(exclude_unset=True) if hasattr(medicine, "model_dump") else medicine
        raw_data["updated_at"] = datetime.utcnow()

        MedicineRepository.update(medicine_id, raw_data)
        return success_response("Medicine updated successfully")

    @staticmethod
    def delete_medicine(medicine_id: str):
        existing = MedicineRepository.get_by_id(medicine_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Medicine Not Found")

        MedicineRepository.delete(medicine_id)
        return success_response("Medicine deleted successfully")