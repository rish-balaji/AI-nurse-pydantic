from pydantic import BaseModel, Field, validator
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
from enum import Enum


class QuestionType(str, Enum):
    """Types of questions the AI nurse can ask."""
    SYMPTOMS = "symptoms"
    HISTORY = "history"
    PAIN_ASSESSMENT = "pain_assessment"
    VITAL_SIGNS = "vital_signs"
    LIFESTYLE = "lifestyle"
    MEDICATIONS = "medications"
    ALLERGIES = "allergies"
    FAMILY_HISTORY = "family_history"
    EMERGENCY = "emergency"


class ResponseType(str, Enum):
    """Types of responses the AI nurse can accept."""
    TEXT = "text"
    MULTIPLE_CHOICE = "multiple_choice"
    SCALE = "scale"
    YES_NO = "yes_no"
    NUMERIC = "numeric"


class AIQuestion(BaseModel):
    """AI-generated question model with Pydantic validation."""
    
    id: str = Field(..., description="Unique question ID")
    question: str = Field(..., min_length=1, max_length=500, description="The question text")
    question_type: QuestionType = Field(..., description="Type of question")
    response_type: ResponseType = Field(..., description="Type of response expected")
    category: str = Field(..., description="Question category")
    required: bool = Field(default=False, description="Whether this question is required")
    priority: int = Field(default=1, ge=1, le=10, description="Question priority (1-10)")
    
    # Response options for multiple choice questions
    options: Optional[List[str]] = Field(None, description="Multiple choice options")
    scale_min: Optional[int] = Field(None, ge=0, description="Minimum scale value")
    scale_max: Optional[int] = Field(None, ge=1, description="Maximum scale value")
    scale_labels: Optional[Dict[str, str]] = Field(None, description="Scale labels (e.g., {'1': 'No pain', '10': 'Worst pain'})")
    
    # Follow-up logic
    follow_up_questions: Optional[List[str]] = Field(None, description="IDs of follow-up questions")
    conditional_response: Optional[str] = Field(None, description="Response that triggers follow-ups")
    
    # Metadata
    created_at: Optional[datetime] = None
    
    @validator('options')
    def validate_options(cls, v):
        """Validate that options are provided for multiple choice questions."""
        if v is not None and len(v) < 2:
            raise ValueError('Multiple choice questions must have at least 2 options')
        return v
    
    @validator('scale_max')
    def validate_scale(cls, v, values):
        """Validate scale range."""
        if v is not None and 'scale_min' in values:
            min_val = values['scale_min']
            if min_val is not None and v <= min_val:
                raise ValueError('Scale maximum must be greater than minimum')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "q1",
                "question": "What symptoms are you currently experiencing?",
                "question_type": "symptoms",
                "response_type": "text",
                "category": "symptoms",
                "required": True,
                "priority": 1
            }
        }


class PatientResponse(BaseModel):
    """Patient response to an AI question."""
    
    question_id: str = Field(..., description="ID of the question being answered")
    response: Union[str, int, float] = Field(..., description="Patient's response")
    response_type: ResponseType = Field(..., description="Type of response given")
    confidence: Optional[float] = Field(None, ge=0, le=1, description="Patient's confidence in response")
    timestamp: Optional[datetime] = None
    
    @validator('response')
    def validate_response(cls, v, values):
        """Validate response based on response type."""
        if 'response_type' in values:
            response_type = values['response_type']
            if response_type == ResponseType.YES_NO:
                if v not in ['yes', 'no', 'Yes', 'No', 'YES', 'NO']:
                    raise ValueError('Yes/No responses must be yes or no')
            elif response_type == ResponseType.NUMERIC:
                if not isinstance(v, (int, float)):
                    raise ValueError('Numeric responses must be numbers')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "question_id": "q1",
                "response": "Headache and fatigue",
                "response_type": "text",
                "confidence": 0.9,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class AssessmentSession(BaseModel):
    """Complete assessment session with questions and responses."""
    
    session_id: str = Field(..., description="Unique session ID")
    patient_id: str = Field(..., description="Patient ID")
    assessment_type: str = Field(..., description="Type of assessment")
    
    # Questions and responses
    questions: List[AIQuestion] = Field(default_factory=list, description="AI-generated questions")
    responses: List[PatientResponse] = Field(default_factory=list, description="Patient responses")
    
    # Session state
    current_question_index: int = Field(default=0, ge=0, description="Current question being asked")
    is_completed: bool = Field(default=False, description="Whether assessment is complete")
    
    # Metadata
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    @validator('current_question_index')
    def validate_question_index(cls, v, values):
        """Validate question index is within bounds."""
        if 'questions' in values and v >= len(values['questions']):
            raise ValueError('Question index cannot exceed number of questions')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "session_id": "session_123",
                "patient_id": "patient_456",
                "assessment_type": "general",
                "current_question_index": 0,
                "is_completed": False
            }
        }


class AssessmentResult(BaseModel):
    """Final assessment result with AI analysis."""
    
    session_id: str = Field(..., description="Assessment session ID")
    patient_id: str = Field(..., description="Patient ID")
    
    # AI Analysis
    risk_level: str = Field(..., description="Assessed risk level (low, medium, high, critical)")
    confidence_score: float = Field(..., ge=0, le=1, description="AI confidence in analysis")
    key_findings: List[str] = Field(default_factory=list, description="Key findings from assessment")
    recommendations: List[str] = Field(default_factory=list, description="AI recommendations")
    
    # Medical assessment
    diagnosis_probability: Optional[Dict[str, float]] = Field(None, description="Probabilities of different diagnoses")
    urgency_level: str = Field(..., description="Urgency level (routine, urgent, emergency)")
    follow_up_required: bool = Field(default=False, description="Whether follow-up is required")
    follow_up_timeline: Optional[str] = Field(None, description="Recommended follow-up timeline")
    
    # Metadata
    analysis_timestamp: Optional[datetime] = None
    
    @validator('risk_level')
    def validate_risk_level(cls, v):
        """Validate risk level values."""
        valid_levels = ['low', 'medium', 'high', 'critical']
        if v.lower() not in valid_levels:
            raise ValueError(f'Risk level must be one of: {valid_levels}')
        return v.lower()
    
    @validator('urgency_level')
    def validate_urgency_level(cls, v):
        """Validate urgency level values."""
        valid_levels = ['routine', 'urgent', 'emergency']
        if v.lower() not in valid_levels:
            raise ValueError(f'Urgency level must be one of: {valid_levels}')
        return v.lower()
    
    class Config:
        json_schema_extra = {
            "example": {
                "session_id": "session_123",
                "patient_id": "patient_456",
                "risk_level": "low",
                "confidence_score": 0.85,
                "key_findings": ["Mild symptoms reported", "No immediate concerns"],
                "recommendations": ["Continue monitoring", "Follow up if symptoms worsen"],
                "urgency_level": "routine",
                "follow_up_required": False
            }
        }


class QuestionFlow(BaseModel):
    """Question flow configuration for different assessment types."""
    
    assessment_type: str = Field(..., description="Type of assessment")
    questions: List[AIQuestion] = Field(..., description="Questions for this assessment type")
    flow_logic: Optional[Dict[str, Any]] = Field(None, description="Flow logic and conditions")
    
    class Config:
        json_schema_extra = {
            "example": {
                "assessment_type": "general",
                "questions": [
                    {
                        "id": "q1",
                        "question": "What symptoms are you experiencing?",
                        "question_type": "symptoms",
                        "response_type": "text",
                        "required": True
                    }
                ]
            }
        } 