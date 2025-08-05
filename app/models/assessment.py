from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class AssessmentStatus(str, Enum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AssessmentType(str, Enum):
    GENERAL = "general"
    CARDIOVASCULAR = "cardiovascular"
    RESPIRATORY = "respiratory"
    NEUROLOGICAL = "neurological"
    EMERGENCY = "emergency"


class VitalSigns(BaseModel):
    """Vital signs data model."""
    
    heart_rate: Optional[int] = Field(None, ge=30, le=200, description="Heart rate in BPM")
    blood_pressure_systolic: Optional[int] = Field(None, ge=70, le=200, description="Systolic blood pressure")
    blood_pressure_diastolic: Optional[int] = Field(None, ge=40, le=130, description="Diastolic blood pressure")
    temperature: Optional[float] = Field(None, ge=35.0, le=42.0, description="Body temperature in Celsius")
    respiratory_rate: Optional[int] = Field(None, ge=8, le=40, description="Respiratory rate per minute")
    oxygen_saturation: Optional[int] = Field(None, ge=70, le=100, description="Oxygen saturation percentage")
    pain_level: Optional[int] = Field(None, ge=0, le=10, description="Pain level on scale of 0-10")
    
    @validator('blood_pressure_systolic', 'blood_pressure_diastolic')
    def validate_blood_pressure(cls, v, values):
        """Validate that systolic is greater than diastolic."""
        if v is not None and 'blood_pressure_systolic' in values:
            systolic = values['blood_pressure_systolic']
            if systolic is not None and v >= systolic:
                raise ValueError('Diastolic pressure must be less than systolic pressure')
        return v


class Assessment(BaseModel):
    """Assessment data model with comprehensive validation."""
    
    id: Optional[str] = None
    patient_id: str = Field(..., description="Patient ID")
    assessment_type: AssessmentType = Field(..., description="Type of assessment")
    status: AssessmentStatus = Field(default=AssessmentStatus.IN_PROGRESS, description="Assessment status")
    
    # Vital signs
    vital_signs: Optional[VitalSigns] = None
    
    # Assessment data
    symptoms: Optional[List[str]] = Field(default_factory=list, description="Patient symptoms")
    questions: Optional[List[Dict[str, Any]]] = Field(default_factory=list, description="AI-generated questions")
    responses: Optional[List[Dict[str, Any]]] = Field(default_factory=list, description="Patient responses")
    
    # AI analysis
    ai_analysis: Optional[str] = Field(None, max_length=5000, description="AI-generated analysis")
    recommendations: Optional[List[str]] = Field(default_factory=list, description="AI recommendations")
    risk_level: Optional[str] = Field(None, description="Assessed risk level")
    
    # Metadata
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    @validator('symptoms')
    def validate_symptoms(cls, v):
        """Validate symptoms list."""
        if v is not None:
            for symptom in v:
                if not isinstance(symptom, str) or len(symptom.strip()) == 0:
                    raise ValueError('Symptoms must be non-empty strings')
        return v
    
    @validator('recommendations')
    def validate_recommendations(cls, v):
        """Validate recommendations list."""
        if v is not None:
            for rec in v:
                if not isinstance(rec, str) or len(rec.strip()) == 0:
                    raise ValueError('Recommendations must be non-empty strings')
        return v


class AssessmentCreate(BaseModel):
    """Model for creating a new assessment."""
    
    patient_id: str = Field(..., description="Patient ID")
    assessment_type: AssessmentType = Field(..., description="Type of assessment")
    vital_signs: Optional[VitalSigns] = None
    symptoms: Optional[List[str]] = Field(default_factory=list)


class AssessmentUpdate(BaseModel):
    """Model for updating an assessment."""
    
    status: Optional[AssessmentStatus] = None
    vital_signs: Optional[VitalSigns] = None
    symptoms: Optional[List[str]] = None
    questions: Optional[List[Dict[str, Any]]] = None
    responses: Optional[List[Dict[str, Any]]] = None
    ai_analysis: Optional[str] = Field(None, max_length=5000)
    recommendations: Optional[List[str]] = None
    risk_level: Optional[str] = None


class AssessmentResponse(BaseModel):
    """Structured response model for assessment data."""
    
    success: bool = True
    message: str = "Assessment data retrieved successfully"
    data: Optional[Assessment] = None
    assessments: Optional[List[Assessment]] = None
    total: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Assessment data retrieved successfully",
                "data": {
                    "id": "assessment_123",
                    "patient_id": "patient_456",
                    "assessment_type": "general",
                    "status": "completed",
                    "vital_signs": {
                        "heart_rate": 72,
                        "blood_pressure_systolic": 120,
                        "blood_pressure_diastolic": 80,
                        "temperature": 37.2,
                        "respiratory_rate": 16,
                        "oxygen_saturation": 98,
                        "pain_level": 2
                    },
                    "symptoms": ["Headache", "Fatigue"],
                    "ai_analysis": "Patient shows mild symptoms...",
                    "recommendations": ["Rest", "Hydration", "Monitor symptoms"],
                    "risk_level": "low",
                    "started_at": "2024-01-15T10:30:00Z",
                    "completed_at": "2024-01-15T10:45:00Z"
                }
            }
        }


class AssessmentSummary(BaseModel):
    """Model for assessment summary and results."""
    
    assessment_id: str
    patient_name: str
    assessment_type: AssessmentType
    status: AssessmentStatus
    risk_level: Optional[str] = None
    key_findings: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    follow_up_required: bool = False
    follow_up_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "assessment_id": "assessment_123",
                "patient_name": "John Doe",
                "assessment_type": "general",
                "status": "completed",
                "risk_level": "low",
                "key_findings": ["Normal vital signs", "Mild headache reported"],
                "recommendations": ["Rest", "Hydration", "Monitor symptoms"],
                "follow_up_required": False,
                "completed_at": "2024-01-15T10:45:00Z"
            }
        } 