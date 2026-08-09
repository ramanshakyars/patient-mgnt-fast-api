import sentry_sdk
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError

from app.core.config import settings
from app.routes.patient_routes import router as patient_router
from app.routes.medicine_routes import router as medicine_router
from app.exceptions.exception_handler import (
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler
)

# Initialize Sentry SDK
sentry_sdk.init(
    dsn=settings.SENTRY_DSN,
    # Send request headers and user IP data to Sentry
    send_default_pii=True,
    # Set traces_sample_rate to 1.0 to capture 100% of transactions for performance monitoring
    traces_sample_rate=1.0,
)

app = FastAPI(
    title="Patient Management API",
    version="1.0.0",
    description="FastAPI CRUD using MongoDB with Sentry Error Tracking"
)

app.include_router(patient_router)
app.include_router(medicine_router)

app.add_exception_handler(
    HTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Patient API Running Successfully"
    }


@app.get("/sentry-debug")
async def trigger_error():
    division_by_zero = 1 / 0