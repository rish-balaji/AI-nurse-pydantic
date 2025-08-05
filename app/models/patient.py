from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class Patient(BaseModel):
    """Patient data model with full validation."""
    
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=100, description="Patient's full name")
    age: int = Field(..., ge=0, le=150, description="Patient's age")
    gender: Gender = Field(..., description="Patient's gender")
    email: Optional[str] = Field(None, pattern=r"^[^@]+@[^@]+\.[^@]+$", description="Patient's email address")
    phone: Optional[str] = Field(None, min_length=10, max_length=15, description="Patient's phone number")
    address: Optional[str] = Field(None, max_length=200, description="Patient's address")
    medical_history: Optional[str] = Field(None, max_length=1000, description="Medical history notes")
    allergies: Optional[List[str]] = Field(default_factory=list, description="List of allergies")
    medications: Optional[List[str]] = Field(default_factory=list, description="Current medications")
    emergency_contact: Optional[str] = Field(None, max_length=100, description="Emergency contact information")
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    @validator('name')
    def validate_name(cls, v):
        """Validate patient name contains only letters and spaces."""
        if not v.replace(' ', '').replace('-', '').replace("'", '').isalpha():
            raise ValueError('Name must contain only letters, spaces, hyphens, and apostrophes')
        return v.title()
    
    @validator('phone')
    def validate_phone(cls, v):
        """Validate phone number format."""
        if v is not None:
            # Remove all non-digit characters
            digits_only = ''.join(filter(str.isdigit, v))
            if len(digits_only) < 10:
                raise ValueError('Phone number must have at least 10 digits')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "age": 35,
                "gender": "male",
                "email": "john.doe@example.com",
                "phone": "+1-555-123-4567",
                "address": "123 Main St, City, State 12345",
                "medical_history": "Hypertension, Type 2 Diabetes",
                "allergies": ["Penicillin", "Peanuts"],
                "medications": ["Metformin", "Lisinopril"],
                "emergency_contact": "Jane Doe - (555) 987-6543"
            }
        }


class PatientCreate(BaseModel):
    """Model for creating a new patient."""
    
    name: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., ge=0, le=150)
    gender: Gender
    email: Optional[str] = Field(None, pattern=r"^[^@]+@[^@]+\.[^@]+$")
    phone: Optional[str] = Field(None, min_length=10, max_length=15)
    address: Optional[str] = Field(None, max_length=200)
    medical_history: Optional[str] = Field(None, max_length=1000)
    allergies: Optional[List[str]] = Field(default_factory=list)
    medications: Optional[List[str]] = Field(default_factory=list)
    emergency_contact: Optional[str] = Field(None, max_length=100)


class PatientUpdate(BaseModel):
    """Model for updating an existing patient."""
    
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    age: Optional[int] = Field(None, ge=0, le=150)
    gender: Optional[Gender] = None
    email: Optional[str] = Field(None, pattern=r"^[^@]+@[^@]+\.[^@]+$")
    phone: Optional[str] = Field(None, min_length=10, max_length=15)
    address: Optional[str] = Field(None, max_length=200)
    medical_history: Optional[str] = Field(None, max_length=1000)
    allergies: Optional[List[str]] = None
    medications: Optional[List[str]] = None
    emergency_contact: Optional[str] = Field(None, max_length=100)


class PatientResponse(BaseModel):
    """Structured response model for patient data."""
    
    success: bool = True
    message: str = "Patient data retrieved successfully"
    data: Optional[Patient] = None
    patients: Optional[List[Patient]] = None
    total: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Patient data retrieved successfully",
                "data": {
                    "id": "patient_123",
                    "name": "John Doe",
                    "age": 35,
                    "gender": "male",
                    "email": "john.doe@example.com",
                    "phone": "+1-555-123-4567",
                    "address": "123 Main St, City, State 12345",
                    "medical_history": "Hypertension, Type 2 Diabetes",
                    "allergies": ["Penicillin", "Peanuts"],
                    "medications": ["Metformin", "Lisinopril"],
                    "emergency_contact": "Jane Doe - (555) 987-6543",
                    "created_at": "2024-01-15T10:30:00Z",
                    "updated_at": "2024-01-15T10:30:00Z"
                }
            }
        } 