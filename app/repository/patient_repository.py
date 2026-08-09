from bson import ObjectId
from app.database.mongodb import patient_collection


class PatientRepository:

    @staticmethod
    def create(patient: dict):
        result = patient_collection.insert_one(patient)
        return str(result.inserted_id)

    @staticmethod
    def get_all(skip: int, limit: int):
        patients = list(
            patient_collection.find().skip(skip).limit(limit)
        )
        return patients

    @staticmethod
    def count():
        return patient_collection.count_documents({})

    @staticmethod
    def get_by_id(patient_id: str):
        if not ObjectId.is_valid(patient_id):
            return None
        return patient_collection.find_one(
            {
                "_id": ObjectId(patient_id)
            }
        )

    @staticmethod
    def update(patient_id: str, patient: dict):
        if not ObjectId.is_valid(patient_id):
            return None
        return patient_collection.update_one(
            {
                "_id": ObjectId(patient_id)
            },
            {
                "$set": patient
            }
        )

    @staticmethod
    def delete(patient_id: str):
        if not ObjectId.is_valid(patient_id):
            return None
        return patient_collection.delete_one(
            {
                "_id": ObjectId(patient_id)
            }
        )