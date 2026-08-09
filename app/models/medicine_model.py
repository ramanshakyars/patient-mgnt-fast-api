from datetime import datetime


class MedicineModel:

    @staticmethod
    def create_medicine(data: dict) -> dict:
        return {
            "name": data.get("name"),
            "description": data.get("description"),
            "manufacturer": data.get("manufacturer"),
            "price": data.get("price"),
            "quantity": data.get("quantity"),
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }