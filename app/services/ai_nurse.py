from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from config import settings


class AIQuestion(BaseModel):
    """AI-generated question model."""
    
    id: str = Field(..., description="Unique question ID")
    question: str = Field(..., description="The question text")
    category: str = Field(..., description="Question category (symptoms, history, etc.)")
    required: bool = Field(default=False, description="Whether this question is required")
    options: Optional[List[str]] = Field(None, description="Multiple choice options if applicable")


class AIAnalysis(BaseModel):
    """AI analysis result model."""
    
    assessment_id: str = Field(..., description="Assessment ID")
    risk_level: str = Field(..., description="Assessed risk level (low, medium, high)")
    confidence_score: float = Field(..., ge=0, le=1, description="AI confidence in analysis")
    key_findings: List[str] = Field(default_factory=list, description="Key findings from assessment")
    recommendations: List[str] = Field(default_factory=list, description="AI recommendations")
    follow_up_required: bool = Field(default=False, description="Whether follow-up is required")
    follow_up_urgency: Optional[str] = Field(None, description="Follow-up urgency level")
    analysis_summary: str = Field(..., description="Detailed analysis summary")


class AIAssessmentService:
    """AI Nurse assessment service with structured responses."""
    
    def __init__(self):
        self.openai_api_key = settings.openai_api_key
    
    def generate_questions(self, patient_data: Dict[str, Any], assessment_type: str) -> List[AIQuestion]:
        """Generate AI-powered assessment questions."""
        # Mock implementation - replace with actual OpenAI integration
        questions = [
            AIQuestion(
                id="q1",
                question="What symptoms are you currently experiencing?",
                category="symptoms",
                required=True
            ),
            AIQuestion(
                id="q2", 
                question="How long have you been experiencing these symptoms?",
                category="timeline",
                required=True
            ),
            AIQuestion(
                id="q3",
                question="Rate your pain level on a scale of 1-10",
                category="pain_assessment",
                required=True,
                options=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
            )
        ]
        
        return questions
    
    def analyze_responses(self, assessment_id: str, responses: List[Dict[str, Any]], 
                         patient_data: Dict[str, Any], vital_signs: Optional[Dict[str, Any]] = None) -> AIAnalysis:
        """Analyze patient responses and generate assessment."""
        # Mock implementation - replace with actual OpenAI integration
        analysis = AIAnalysis(
            assessment_id=assessment_id,
            risk_level="low",
            confidence_score=0.85,
            key_findings=[
                "Patient reports mild symptoms",
                "Vital signs within normal range",
                "No immediate concerns identified"
            ],
            recommendations=[
                "Continue monitoring symptoms",
                "Maintain current medication regimen",
                "Follow up if symptoms worsen"
            ],
            follow_up_required=False,
            analysis_summary="Patient presents with mild symptoms that appear to be well-managed. No immediate intervention required."
        )
        
        return analysis
    
    def generate_assessment_summary(self, assessment_data: Dict[str, Any]) -> str:
        """Generate a comprehensive assessment summary."""
        # Mock implementation - replace with actual OpenAI integration
        return """
        Assessment Summary:
        
        Patient: {patient_name}
        Assessment Type: {assessment_type}
        Risk Level: {risk_level}
        
        Key Findings:
        - {findings}
        
        Recommendations:
        - {recommendations}
        
        Follow-up: {follow_up_status}
        """.format(
            patient_name=assessment_data.get("patient_name", "Unknown"),
            assessment_type=assessment_data.get("assessment_type", "General"),
            risk_level=assessment_data.get("risk_level", "Unknown"),
            findings="\n- ".join(assessment_data.get("findings", [])),
            recommendations="\n- ".join(assessment_data.get("recommendations", [])),
            follow_up_status="Required" if assessment_data.get("follow_up_required") else "Not required"
        ) 