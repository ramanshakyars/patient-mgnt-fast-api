from bson import ObjectId
from app.database.mongodb import medicine_collection

class MedicineRepository:
    @staticmethod
    def get_by_id(medicine_id: str):
        if not ObjectId.is_valid(medicine_id):
            return None
        return medicine_collection.find_one(
            {
                "_id": ObjectId(medicine_id)
            }
        )

    @staticmethod
    def create(medicine: dict):
        result = medicine_collection.insert_one(medicine)
        return str(result.inserted_id)


    @staticmethod
    def update(medicine_id: str, medicine: dict):
        if not ObjectId.is_valid(medicine_id):
            return None
        return medicine_collection.update_one(
            {
                "_id": ObjectId(medicine_id)
            },
            {
                "$set": medicine
            }
        )   

    @staticmethod
    def delete(medicine_id: str):
        if not ObjectId.is_valid(medicine_id):
            return None
        return medicine_collection.delete_one(
            {
                "_id": ObjectId(medicine_id)
            }
        )         

    @staticmethod
    def get_all(skip: int, limit: int):
        medicines = list(
            medicine_collection.find().skip(skip).limit(limit)
        )
        return medicines

    @staticmethod
    def count():
        return medicine_collection.count_documents({})