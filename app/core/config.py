import os
from dotenv import load_dotenv

# Load .env from app directory or project root
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app_env_path = os.path.join(base_dir, ".env")
if os.path.exists(app_env_path):
    load_dotenv(dotenv_path=app_env_path)
load_dotenv()


class Settings:
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "patient_db")
    COLLECTION_NAME: str = os.getenv("COLLECTION_NAME", "patients")
    MEDICAL_RECORDS_COLLECTION_NAME: str = os.getenv("MEDICAL_RECORDS_COLLECTION_NAME", "medical_records")
    MEDICINE_COLLECTION_NAME: str = os.getenv("MEDICINE_COLLECTION_NAME", "medicines")
    SENTRY_DSN: str = os.getenv(
        "SENTRY_DSN",
        "https://87d90fc166bda4c50270c8a25a18fbc8@o4511870835818496.ingest.de.sentry.io/4511871314690128"
    )


settings = Settings()
