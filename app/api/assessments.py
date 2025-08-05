from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from datetime import datetime
import uuid
from typing import List, Dict, Any

from app.models.assessment import Assessment, AssessmentCreate, AssessmentUpdate, AssessmentResponse, AssessmentSummary
from app.models.responses import SuccessResponse, ErrorResponse, PaginatedResponse

assessments_bp = Blueprint('assessments', __name__)

# In-memory storage (replace with database in production)
assessments_db: Dict[str, Assessment] = {}


@assessments_bp.route('/', methods=['GET'])
def get_assessments():
    """Get all assessments with pagination."""
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 10))
        patient_id = request.args.get('patient_id')
        
        # Validate pagination parameters
        if page < 1 or limit < 1 or limit > 100:
            return jsonify(ErrorResponse(
                success=False,
                message="Invalid pagination parameters",
                error_code="INVALID_PAGINATION",
                error_details="Page must be >= 1, limit must be between 1 and 100"
            ).dict()), 400
        
        # Filter assessments by patient_id if provided
        assessments_list = list(assessments_db.values())
        if patient_id:
            assessments_list = [a for a in assessments_list if a.patient_id == patient_id]
        
        total = len(assessments_list)
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_assessments = assessments_list[start_idx:end_idx]
        
        total_pages = (total + limit - 1) // limit
        
        response = PaginatedResponse(
            message="Assessments retrieved successfully",
            data=paginated_assessments,
            total=total,
            page=page,
            limit=limit,
            total_pages=total_pages,
            has_next=page < total_pages,
            has_prev=page > 1,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve assessments",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@assessments_bp.route('/', methods=['POST'])
def create_assessment():
    """Create a new assessment."""
    try:
        # Parse and validate request data
        data = request.get_json()
        if not data:
            return jsonify(ErrorResponse(
                success=False,
                message="No data provided",
                error_code="MISSING_DATA",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Validate assessment data using Pydantic
        assessment_create = AssessmentCreate(**data)
        
        # Create assessment with ID and timestamps
        assessment = Assessment(
            id=str(uuid.uuid4()),
            **assessment_create.dict(),
            started_at=datetime.now(),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # Store assessment
        assessments_db[assessment.id] = assessment
        
        response = SuccessResponse(
            message="Assessment created successfully",
            data=assessment,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 201
        
    except ValidationError as e:
        # Handle Pydantic validation errors
        field_errors = {}
        for error in e.errors():
            field = error['loc'][0] if error['loc'] else 'unknown'
            field_errors[field] = [error['msg']]
        
        return jsonify(ErrorResponse(
            success=False,
            message="Validation error occurred",
            error_code="VALIDATION_ERROR",
            error_details="Invalid assessment data provided",
            field_errors=field_errors,
            timestamp=datetime.now()
        ).dict()), 400
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to create assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@assessments_bp.route('/<assessment_id>', methods=['GET'])
def get_assessment(assessment_id: str):
    """Get a specific assessment by ID."""
    try:
        assessment = assessments_db.get(assessment_id)
        if not assessment:
            return jsonify(ErrorResponse(
                success=False,
                message="Assessment not found",
                error_code="ASSESSMENT_NOT_FOUND",
                error_details=f"Assessment with ID {assessment_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        response = SuccessResponse(
            message="Assessment retrieved successfully",
            data=assessment,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@assessments_bp.route('/<assessment_id>', methods=['PUT'])
def update_assessment(assessment_id: str):
    """Update an existing assessment."""
    try:
        assessment = assessments_db.get(assessment_id)
        if not assessment:
            return jsonify(ErrorResponse(
                success=False,
                message="Assessment not found",
                error_code="ASSESSMENT_NOT_FOUND",
                error_details=f"Assessment with ID {assessment_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        # Parse and validate request data
        data = request.get_json()
        if not data:
            return jsonify(ErrorResponse(
                success=False,
                message="No data provided",
                error_code="MISSING_DATA",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Validate update data using Pydantic
        assessment_update = AssessmentUpdate(**data)
        
        # Update assessment fields
        update_data = assessment_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(assessment, field, value)
        
        assessment.updated_at = datetime.now()
        
        # Update completion time if status changed to completed
        if assessment.status.value == "completed" and not assessment.completed_at:
            assessment.completed_at = datetime.now()
        
        response = SuccessResponse(
            message="Assessment updated successfully",
            data=assessment,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except ValidationError as e:
        # Handle Pydantic validation errors
        field_errors = {}
        for error in e.errors():
            field = error['loc'][0] if error['loc'] else 'unknown'
            field_errors[field] = [error['msg']]
        
        return jsonify(ErrorResponse(
            success=False,
            message="Validation error occurred",
            error_code="VALIDATION_ERROR",
            error_details="Invalid assessment data provided",
            field_errors=field_errors,
            timestamp=datetime.now()
        ).dict()), 400
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to update assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@assessments_bp.route('/<assessment_id>', methods=['DELETE'])
def delete_assessment(assessment_id: str):
    """Delete an assessment."""
    try:
        assessment = assessments_db.get(assessment_id)
        if not assessment:
            return jsonify(ErrorResponse(
                success=False,
                message="Assessment not found",
                error_code="ASSESSMENT_NOT_FOUND",
                error_details=f"Assessment with ID {assessment_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        # Delete assessment
        del assessments_db[assessment_id]
        
        response = SuccessResponse(
            message="Assessment deleted successfully",
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to delete assessment",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@assessments_bp.route('/<assessment_id>/summary', methods=['GET'])
def get_assessment_summary(assessment_id: str):
    """Get assessment summary and results."""
    try:
        assessment = assessments_db.get(assessment_id)
        if not assessment:
            return jsonify(ErrorResponse(
                success=False,
                message="Assessment not found",
                error_code="ASSESSMENT_NOT_FOUND",
                error_details=f"Assessment with ID {assessment_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        # Create summary (in a real app, you'd get patient name from database)
        summary = AssessmentSummary(
            assessment_id=assessment.id,
            patient_name="Patient",  # Would get from patient database
            assessment_type=assessment.assessment_type,
            status=assessment.status,
            risk_level=assessment.risk_level,
            key_findings=assessment.symptoms or [],
            recommendations=assessment.recommendations or [],
            follow_up_required=assessment.status.value == "completed" and assessment.risk_level in ["medium", "high"],
            follow_up_date=assessment.completed_at,
            completed_at=assessment.completed_at
        )
        
        response = SuccessResponse(
            message="Assessment summary retrieved successfully",
            data=summary,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve assessment summary",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500 