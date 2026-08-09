from datetime import datetime
from fastapi import HTTPException

from app.models.patient_model import PatientModel
from app.repository.patient_repository import PatientRepository
from app.utils.response import success_response


def patient_serializer(patient):
    if patient and "_id" in patient:
        patient["id"] = str(patient["_id"])
        del patient["_id"]
    return patient


class PatientService:

    @staticmethod
    def create_patient(patient):
        patient_data = PatientModel.create_patient(
            patient.model_dump()
        )
        patient_id = PatientRepository.create(
            patient_data
        )
        return success_response(
            "Patient Created Successfully",
            {
                "id": patient_id
            }
        )

    @staticmethod
    def get_patients(page: int, limit: int):
        skip = (page - 1) * limit
        patients = PatientRepository.get_all(
            skip,
            limit
        )
        total = PatientRepository.count()
        patient_list = []
        for patient in patients:
            patient_list.append(
                patient_serializer(patient)
            )

        return success_response(
            "Patients fetched successfully",
            {
                "page": page,
                "limit": limit,
                "total": total,
                "patients": patient_list
            }
        )

    @staticmethod
    def get_patient_by_id(patient_id: str):
        patient = PatientRepository.get_by_id(patient_id)
        if not patient:
            raise HTTPException(
                status_code=404,
                detail="Patient Not Found"
            )
        return success_response(
            "Patient fetched successfully",
            patient_serializer(patient)
        )

    @staticmethod
    def update_patient(patient_id, patient):
        existing = PatientRepository.get_by_id(patient_id)
        if not existing:
            raise HTTPException(
                status_code=404,
                detail="Patient Not Found"
            )

        update_data = patient.model_dump()
        update_data["updated_at"] = datetime.utcnow()

        PatientRepository.update(
            patient_id,
            update_data
        )

        return success_response(
            "Patient Updated Successfully"
        )

    @staticmethod
    def patch_patient(patient_id, patient):
        existing = PatientRepository.get_by_id(patient_id)
        if not existing:
            raise HTTPException(
                status_code=404,
                detail="Patient Not Found"
            )

        update_data = patient.model_dump(
            exclude_unset=True
        )
        update_data["updated_at"] = datetime.utcnow()

        PatientRepository.update(
            patient_id,
            update_data
        )

        return success_response(
            "Patient Updated Successfully"
        )

    @staticmethod
    def delete_patient(patient_id):
        existing = PatientRepository.get_by_id(
            patient_id
        )
        if not existing:
            raise HTTPException(
                status_code=404,
                detail="Patient Not Found"
            )

        PatientRepository.delete(patient_id)

        return success_response(
            "Patient Deleted Successfully"
        )