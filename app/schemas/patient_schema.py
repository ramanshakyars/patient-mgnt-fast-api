from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal


class PatientCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    age: int = Field(..., ge=0, le=120)
    gender: Literal["Male", "Female", "Other"]
    phone: str = Field(..., min_length=10, max_length=10)
    email: EmailStr
    address: str = Field(..., min_length=5)


class PatientUpdate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    age: int = Field(..., ge=0, le=120)
    gender: Literal["Male", "Female", "Other"]
    phone: str = Field(..., min_length=10, max_length=10)
    email: EmailStr
    address: str = Field(..., min_length=5)


class PatientPatch(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    age: Optional[int] = Field(None, ge=0, le=120)
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=10)
    email: Optional[EmailStr] = None
    address: Optional[str] = Field(None, min_length=5)