from datetime import datetime


class PatientModel:
    @staticmethod
    def create_patient(data: dict) -> dict:
        return {
            "name": data["name"],
            "age": data["age"],
            "gender": data["gender"],
            "phone": data["phone"],
            "email": data["email"],
            "address": data["address"],
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }