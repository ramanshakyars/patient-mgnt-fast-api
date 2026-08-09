from pydantic import BaseModel, Field
from typing import Optional

class MedicineCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    manufacturer: Optional[str] = Field(None, max_length=100)
    price: float = Field(..., gt=0)
    quantity: int = Field(..., gt=0)

class MedicineUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    manufacturer: Optional[str] = Field(None, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0)

class MedicinePatch(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    manufacturer: Optional[str] = Field(None, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0) 

class Medicine(BaseModel):
    id: str
    name: str
    description: Optional[str]
    manufacturer: Optional[str]
    price: float
    quantity: int

    class Config:
        orm_mode = True 
        
            