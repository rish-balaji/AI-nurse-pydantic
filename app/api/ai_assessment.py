from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from datetime import datetime
from typing import Dict, Any

from app.services.enhanced_ai_nurse import EnhancedAINurseService
from app.models.ai_questions import AIQuestion, PatientResponse, AssessmentSession, AssessmentResult
from app.models.responses import SuccessResponse, ErrorResponse

ai_assessment_bp = Blueprint('ai_assessment', __name__)

# Initialize the enhanced AI nurse service
ai_nurse_service = EnhancedAINurseService()


@ai_assessment_bp.route('/start', methods=['POST'])
def start_assessment():
    """Start a new AI assessment session."""
    try:
        data = request.get_json()
        if not data:
            return jsonify(ErrorResponse(
                success=False,
                message="No data provided",
                error_code="MISSING_DATA",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Extract required fields
        patient_id = data.get('patient_id')
        assessment_type = data.get('assessment_type', 'general')
        patient_data = data.get('patient_data', {})
        
        if not patient_id:
            return jsonify(ErrorResponse(
                success=False,
                message="Patient ID is required",
                error_code="MISSING_PATIENT_ID",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Start assessment session
        session = ai_nurse_service.start_assessment(patient_id, assessment_type, patient_data)
        
        # Get first question
        current_question = ai_nurse_service.get_current_question(session.session_id)
        
        response_data = {
            "session_id": session.session_id,
            "patient_id": session.patient_id,
            "assessment_type": session.assessment_type,
            "total_questions": len(session.questions),
            "current_question": current_question.dict() if current_question else None,
            "progress": {
                "current": 1,
                "total": len(session.questions)
            }
        }
        
        return jsonify(SuccessResponse(
            message="Assessment started successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 201
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to start assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/<session_id>/question', methods=['GET'])
def get_current_question(session_id: str):
    """Get the current question for an assessment session."""
    try:
        current_question = ai_nurse_service.get_current_question(session_id)
        
        if not current_question:
            return jsonify(ErrorResponse(
                success=False,
                message="No current question found",
                error_code="NO_QUESTION",
                error_details="Assessment may be completed or session not found",
                timestamp=datetime.now()
            ).dict()), 404
        
        session_status = ai_nurse_service.get_session_status(session_id)
        
        response_data = {
            "question": current_question.dict(),
            "session_status": session_status,
            "progress": {
                "current": session_status['current_question_index'] + 1,
                "total": session_status['total_questions']
            }
        }
        
        return jsonify(SuccessResponse(
            message="Current question retrieved successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to get current question",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/<session_id>/respond', methods=['POST'])
def submit_response(session_id: str):
    """Submit a response to the current question."""
    try:
        data = request.get_json()
        if not data:
            return jsonify(ErrorResponse(
                success=False,
                message="No response data provided",
                error_code="MISSING_DATA",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Submit response
        result = ai_nurse_service.submit_response(session_id, data)
        
        if not result.success:
            return jsonify(result.dict()), 400
        
        # Get next question if available
        next_question = ai_nurse_service.get_current_question(session_id)
        session_status = ai_nurse_service.get_session_status(session_id)
        
        response_data = {
            "session_id": session_id,
            "response_accepted": True,
            "next_question": next_question.dict() if next_question else None,
            "session_status": session_status,
            "is_completed": session_status['is_completed'] if session_status else False
        }
        
        return jsonify(SuccessResponse(
            message="Response submitted successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to submit response",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/<session_id>/complete', methods=['POST'])
def complete_assessment(session_id: str):
    """Complete an assessment and get results."""
    try:
        data = request.get_json() or {}
        patient_data = data.get('patient_data', {})
        
        # Complete assessment
        result = ai_nurse_service.complete_assessment(session_id, patient_data)
        
        response_data = {
            "session_id": session_id,
            "assessment_result": result.dict(),
            "summary": {
                "risk_level": result.risk_level,
                "urgency_level": result.urgency_level,
                "confidence_score": result.confidence_score,
                "follow_up_required": result.follow_up_required,
                "key_findings_count": len(result.key_findings),
                "recommendations_count": len(result.recommendations)
            }
        }
        
        return jsonify(SuccessResponse(
            message="Assessment completed successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 200
        
    except ValueError as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Session not found",
            error_code="SESSION_NOT_FOUND",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 404
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to complete assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/<session_id>/status', methods=['GET'])
def get_session_status(session_id: str):
    """Get the status of an assessment session."""
    try:
        status = ai_nurse_service.get_session_status(session_id)
        
        if not status:
            return jsonify(ErrorResponse(
                success=False,
                message="Session not found",
                error_code="SESSION_NOT_FOUND",
                timestamp=datetime.now()
            ).dict()), 404
        
        return jsonify(SuccessResponse(
            message="Session status retrieved successfully",
            data=status,
            timestamp=datetime.now()
        ).dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to get session status",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/<session_id>/questions', methods=['GET'])
def get_all_questions(session_id: str):
    """Get all questions for an assessment session."""
    try:
        session_status = ai_nurse_service.get_session_status(session_id)
        
        if not session_status:
            return jsonify(ErrorResponse(
                success=False,
                message="Session not found",
                error_code="SESSION_NOT_FOUND",
                timestamp=datetime.now()
            ).dict()), 404
        
        # Get session from service
        session = ai_nurse_service.active_sessions.get(session_id)
        if not session:
            return jsonify(ErrorResponse(
                success=False,
                message="Session not found",
                error_code="SESSION_NOT_FOUND",
                timestamp=datetime.now()
            ).dict()), 404
        
        questions_data = []
        for i, question in enumerate(session.questions):
            question_data = question.dict()
            question_data['question_number'] = i + 1
            question_data['is_answered'] = i < session.current_question_index
            questions_data.append(question_data)
        
        response_data = {
            "session_id": session_id,
            "total_questions": len(questions_data),
            "current_question_index": session.current_question_index,
            "is_completed": session.is_completed,
            "questions": questions_data
        }
        
        return jsonify(SuccessResponse(
            message="Questions retrieved successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to get questions",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@ai_assessment_bp.route('/question-types', methods=['GET'])
def get_question_types():
    """Get available question types and response types."""
    try:
        from app.models.ai_questions import QuestionType, ResponseType
        
        question_types = [qt.value for qt in QuestionType]
        response_types = [rt.value for rt in ResponseType]
        
        response_data = {
            "question_types": question_types,
            "response_types": response_types,
            "assessment_types": [
                "general",
                "cardiovascular", 
                "respiratory",
                "emergency",
                "pain_assessment"
            ]
        }
        
        return jsonify(SuccessResponse(
            message="Question types retrieved successfully",
            data=response_data,
            timestamp=datetime.now()
        ).dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to get question types",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500 