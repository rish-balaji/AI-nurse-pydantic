from pydantic import BaseModel, Field, ValidationError
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
import uuid
import openai
from config import settings

from app.models.ai_questions import (
    AIQuestion, PatientResponse, AssessmentSession, AssessmentResult,
    QuestionType, ResponseType, QuestionFlow
)
from app.models.responses import SuccessResponse, ErrorResponse


class AIQuestionGenerator:
    """Generates AI-powered questions using Pydantic models."""
    
    def __init__(self):
        self.openai_api_key = settings.openai_api_key
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
    
    def generate_questions_for_assessment(self, assessment_type: str, patient_data: Dict[str, Any]) -> List[AIQuestion]:
        """Generate AI questions for a specific assessment type."""
        
        # Predefined question flows for different assessment types
        question_flows = {
            "general": self._get_general_questions(),
            "cardiovascular": self._get_cardiovascular_questions(),
            "respiratory": self._get_respiratory_questions(),
            "emergency": self._get_emergency_questions(),
            "pain_assessment": self._get_pain_assessment_questions()
        }
        
        # Get base questions for assessment type
        base_questions = question_flows.get(assessment_type, self._get_general_questions())
        
        # Customize questions based on patient data
        customized_questions = self._customize_questions(base_questions, patient_data)
        
        return customized_questions
    
    def _get_general_questions(self) -> List[AIQuestion]:
        """Get general assessment questions."""
        return [
            AIQuestion(
                id="q1_symptoms",
                question="What symptoms are you currently experiencing?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.TEXT,
                category="symptoms",
                required=True,
                priority=1
            ),
            AIQuestion(
                id="q2_duration",
                question="How long have you been experiencing these symptoms?",
                question_type=QuestionType.HISTORY,
                response_type=ResponseType.TEXT,
                category="timeline",
                required=True,
                priority=2
            ),
            AIQuestion(
                id="q3_pain_level",
                question="Rate your pain level on a scale of 1-10",
                question_type=QuestionType.PAIN_ASSESSMENT,
                response_type=ResponseType.SCALE,
                category="pain_assessment",
                required=True,
                priority=3,
                scale_min=1,
                scale_max=10,
                scale_labels={
                    "1": "No pain",
                    "5": "Moderate pain",
                    "10": "Worst pain imaginable"
                }
            ),
            AIQuestion(
                id="q4_medications",
                question="Are you currently taking any medications?",
                question_type=QuestionType.MEDICATIONS,
                response_type=ResponseType.YES_NO,
                category="medications",
                required=False,
                priority=4
            ),
            AIQuestion(
                id="q5_allergies",
                question="Do you have any known allergies?",
                question_type=QuestionType.ALLERGIES,
                response_type=ResponseType.YES_NO,
                category="allergies",
                required=False,
                priority=5
            )
        ]
    
    def _get_cardiovascular_questions(self) -> List[AIQuestion]:
        """Get cardiovascular assessment questions."""
        return [
            AIQuestion(
                id="q1_chest_pain",
                question="Are you experiencing chest pain or discomfort?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.YES_NO,
                category="cardiovascular",
                required=True,
                priority=1
            ),
            AIQuestion(
                id="q2_shortness_breath",
                question="Do you have shortness of breath?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.YES_NO,
                category="cardiovascular",
                required=True,
                priority=2
            ),
            AIQuestion(
                id="q3_heart_rate",
                question="What is your current heart rate? (if known)",
                question_type=QuestionType.VITAL_SIGNS,
                response_type=ResponseType.NUMERIC,
                category="vital_signs",
                required=False,
                priority=3
            ),
            AIQuestion(
                id="q4_activity_level",
                question="How would you describe your current activity level?",
                question_type=QuestionType.LIFESTYLE,
                response_type=ResponseType.MULTIPLE_CHOICE,
                category="lifestyle",
                required=False,
                priority=4,
                options=["Sedentary", "Light activity", "Moderate activity", "Very active"]
            )
        ]
    
    def _get_respiratory_questions(self) -> List[AIQuestion]:
        """Get respiratory assessment questions."""
        return [
            AIQuestion(
                id="q1_cough",
                question="Do you have a cough?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.YES_NO,
                category="respiratory",
                required=True,
                priority=1
            ),
            AIQuestion(
                id="q2_breathing_difficulty",
                question="Are you having difficulty breathing?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.YES_NO,
                category="respiratory",
                required=True,
                priority=2
            ),
            AIQuestion(
                id="q3_fever",
                question="Do you have a fever?",
                question_type=QuestionType.SYMPTOMS,
                response_type=ResponseType.YES_NO,
                category="respiratory",
                required=True,
                priority=3
            ),
            AIQuestion(
                id="q4_temperature",
                question="What is your current temperature? (if known)",
                question_type=QuestionType.VITAL_SIGNS,
                response_type=ResponseType.NUMERIC,
                category="vital_signs",
                required=False,
                priority=4
            )
        ]
    
    def _get_emergency_questions(self) -> List[AIQuestion]:
        """Get emergency assessment questions."""
        return [
            AIQuestion(
                id="q1_severe_pain",
                question="Are you experiencing severe pain?",
                question_type=QuestionType.EMERGENCY,
                response_type=ResponseType.YES_NO,
                category="emergency",
                required=True,
                priority=1
            ),
            AIQuestion(
                id="q2_consciousness",
                question="Are you fully conscious and alert?",
                question_type=QuestionType.EMERGENCY,
                response_type=ResponseType.YES_NO,
                category="emergency",
                required=True,
                priority=2
            ),
            AIQuestion(
                id="q3_bleeding",
                question="Are you experiencing any bleeding?",
                question_type=QuestionType.EMERGENCY,
                response_type=ResponseType.YES_NO,
                category="emergency",
                required=True,
                priority=3
            ),
            AIQuestion(
                id="q4_location",
                question="What is your current location?",
                question_type=QuestionType.EMERGENCY,
                response_type=ResponseType.TEXT,
                category="emergency",
                required=True,
                priority=4
            )
        ]
    
    def _get_pain_assessment_questions(self) -> List[AIQuestion]:
        """Get pain assessment questions."""
        return [
            AIQuestion(
                id="q1_pain_location",
                question="Where is the pain located?",
                question_type=QuestionType.PAIN_ASSESSMENT,
                response_type=ResponseType.TEXT,
                category="pain_assessment",
                required=True,
                priority=1
            ),
            AIQuestion(
                id="q2_pain_intensity",
                question="Rate your pain intensity on a scale of 1-10",
                question_type=QuestionType.PAIN_ASSESSMENT,
                response_type=ResponseType.SCALE,
                category="pain_assessment",
                required=True,
                priority=2,
                scale_min=1,
                scale_max=10,
                scale_labels={
                    "1": "No pain",
                    "5": "Moderate pain",
                    "10": "Worst pain imaginable"
                }
            ),
            AIQuestion(
                id="q3_pain_quality",
                question="How would you describe the pain?",
                question_type=QuestionType.PAIN_ASSESSMENT,
                response_type=ResponseType.MULTIPLE_CHOICE,
                category="pain_assessment",
                required=True,
                priority=3,
                options=["Sharp", "Dull", "Throbbing", "Burning", "Cramping", "Aching"]
            ),
            AIQuestion(
                id="q4_pain_duration",
                question="How long has the pain been present?",
                question_type=QuestionType.PAIN_ASSESSMENT,
                response_type=ResponseType.TEXT,
                category="pain_assessment",
                required=True,
                priority=4
            )
        ]
    
    def _customize_questions(self, questions: List[AIQuestion], patient_data: Dict[str, Any]) -> List[AIQuestion]:
        """Customize questions based on patient data."""
        # Add patient-specific follow-up questions
        customized_questions = questions.copy()
        
        # Add age-specific questions
        if patient_data.get('age', 0) > 65:
            customized_questions.append(
                AIQuestion(
                    id="q_elderly_fall",
                    question="Have you experienced any falls recently?",
                    question_type=QuestionType.HISTORY,
                    response_type=ResponseType.YES_NO,
                    category="elderly_care",
                    required=False,
                    priority=6
                )
            )
        
        # Add medication-specific questions
        if patient_data.get('medications'):
            customized_questions.append(
                AIQuestion(
                    id="q_medication_side_effects",
                    question="Are you experiencing any side effects from your medications?",
                    question_type=QuestionType.MEDICATIONS,
                    response_type=ResponseType.YES_NO,
                    category="medications",
                    required=False,
                    priority=7
                )
            )
        
        return customized_questions


class AIAssessmentAnalyzer:
    """Analyzes patient responses using AI and Pydantic models."""
    
    def __init__(self):
        self.openai_api_key = settings.openai_api_key
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
    
    def analyze_responses(self, session: AssessmentSession, patient_data: Dict[str, Any]) -> AssessmentResult:
        """Analyze patient responses and generate assessment result."""
        
        # Convert responses to analysis format
        response_text = self._format_responses_for_analysis(session.responses)
        
        # Generate AI analysis
        analysis = self._generate_ai_analysis(response_text, patient_data, session.assessment_type)
        
        # Create structured assessment result
        result = AssessmentResult(
            session_id=session.session_id,
            patient_id=session.patient_id,
            risk_level=analysis.get('risk_level', 'low'),
            confidence_score=analysis.get('confidence_score', 0.5),
            key_findings=analysis.get('key_findings', []),
            recommendations=analysis.get('recommendations', []),
            urgency_level=analysis.get('urgency_level', 'routine'),
            follow_up_required=analysis.get('follow_up_required', False),
            follow_up_timeline=analysis.get('follow_up_timeline'),
            analysis_timestamp=datetime.now()
        )
        
        return result
    
    def _format_responses_for_analysis(self, responses: List[PatientResponse]) -> str:
        """Format patient responses for AI analysis."""
        formatted = "Patient Responses:\n"
        for response in responses:
            formatted += f"- {response.question_id}: {response.response}\n"
        return formatted
    
    def _generate_ai_analysis(self, response_text: str, patient_data: Dict[str, Any], assessment_type: str) -> Dict[str, Any]:
        """Generate AI analysis of patient responses."""
        
        # Mock AI analysis (replace with actual OpenAI integration)
        analysis = {
            'risk_level': 'low',
            'confidence_score': 0.85,
            'key_findings': [
                'Patient reports mild symptoms',
                'No immediate concerns identified',
                'Symptoms appear manageable'
            ],
            'recommendations': [
                'Continue monitoring symptoms',
                'Follow up if symptoms worsen',
                'Maintain current medication regimen'
            ],
            'urgency_level': 'routine',
            'follow_up_required': False,
            'follow_up_timeline': '1 week'
        }
        
        # Adjust based on assessment type
        if assessment_type == "emergency":
            analysis['risk_level'] = 'high'
            analysis['urgency_level'] = 'emergency'
            analysis['follow_up_required'] = True
            analysis['follow_up_timeline'] = 'immediate'
        
        return analysis


class EnhancedAINurseService:
    """Enhanced AI Nurse service with Pydantic-structured question flow."""
    
    def __init__(self):
        self.question_generator = AIQuestionGenerator()
        self.analyzer = AIAssessmentAnalyzer()
        self.active_sessions: Dict[str, AssessmentSession] = {}
    
    def start_assessment(self, patient_id: str, assessment_type: str, patient_data: Dict[str, Any]) -> AssessmentSession:
        """Start a new assessment session."""
        
        # Generate questions for this assessment
        questions = self.question_generator.generate_questions_for_assessment(assessment_type, patient_data)
        
        # Create assessment session
        session = AssessmentSession(
            session_id=str(uuid.uuid4()),
            patient_id=patient_id,
            assessment_type=assessment_type,
            questions=questions,
            started_at=datetime.now()
        )
        
        # Store session
        self.active_sessions[session.session_id] = session
        
        return session
    
    def get_current_question(self, session_id: str) -> Optional[AIQuestion]:
        """Get the current question for a session."""
        session = self.active_sessions.get(session_id)
        if not session or session.is_completed:
            return None
        
        if session.current_question_index < len(session.questions):
            return session.questions[session.current_question_index]
        
        return None
    
    def submit_response(self, session_id: str, response_data: Dict[str, Any]) -> SuccessResponse:
        """Submit a patient response to the current question."""
        session = self.active_sessions.get(session_id)
        if not session:
            return ErrorResponse(
                success=False,
                message="Session not found",
                error_code="SESSION_NOT_FOUND"
            )
        
        if session.is_completed:
            return ErrorResponse(
                success=False,
                message="Assessment already completed",
                error_code="ASSESSMENT_COMPLETED"
            )
        
        # Validate response data
        try:
            response = PatientResponse(
                question_id=response_data['question_id'],
                response=response_data['response'],
                response_type=response_data['response_type'],
                confidence=response_data.get('confidence'),
                timestamp=datetime.now()
            )
        except ValidationError as e:
            return ErrorResponse(
                success=False,
                message="Invalid response data",
                error_code="VALIDATION_ERROR",
                field_errors={field: [error['msg']] for field, error in e.errors()}
            )
        
        # Add response to session
        session.responses.append(response)
        
        # Move to next question
        session.current_question_index += 1
        
        # Check if assessment is complete
        if session.current_question_index >= len(session.questions):
            session.is_completed = True
            session.completed_at = datetime.now()
        
        return SuccessResponse(
            message="Response submitted successfully",
            data={
                "session_id": session_id,
                "current_question_index": session.current_question_index,
                "is_completed": session.is_completed,
                "total_questions": len(session.questions)
            }
        )
    
    def complete_assessment(self, session_id: str, patient_data: Dict[str, Any]) -> AssessmentResult:
        """Complete an assessment and generate results."""
        session = self.active_sessions.get(session_id)
        if not session:
            raise ValueError("Session not found")
        
        if not session.is_completed:
            session.is_completed = True
            session.completed_at = datetime.now()
        
        # Generate assessment result
        result = self.analyzer.analyze_responses(session, patient_data)
        
        return result
    
    def get_session_status(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get the status of an assessment session."""
        session = self.active_sessions.get(session_id)
        if not session:
            return None
        
        return {
            "session_id": session.session_id,
            "patient_id": session.patient_id,
            "assessment_type": session.assessment_type,
            "current_question_index": session.current_question_index,
            "total_questions": len(session.questions),
            "is_completed": session.is_completed,
            "started_at": session.started_at,
            "completed_at": session.completed_at
        } 