from pymongo import MongoClient
from app.core.config import settings

client = MongoClient(settings.MONGO_URI)
db = client[settings.DATABASE_NAME]
patient_collection = db[settings.COLLECTION_NAME]
medical_records_collection = db[settings.MEDICAL_RECORDS_COLLECTION_NAME]
medicine_collection = db[settings.MEDICINE_COLLECTION_NAME]