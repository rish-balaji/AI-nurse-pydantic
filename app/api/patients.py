from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from datetime import datetime
import uuid
import json
from typing import List, Dict, Any

from app.models.patient import Patient, PatientCreate, PatientUpdate, PatientResponse
from app.models.responses import SuccessResponse, ErrorResponse, PaginatedResponse

patients_bp = Blueprint('patients', __name__)

# In-memory storage (replace with database in production)
patients_db: Dict[str, Patient] = {}


@patients_bp.route('/', methods=['GET'])
def get_patients():
    """Get all patients with pagination."""
    try:
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 10))
        
        # Validate pagination parameters
        if page < 1 or limit < 1 or limit > 100:
            return jsonify(ErrorResponse(
                success=False,
                message="Invalid pagination parameters",
                error_code="INVALID_PAGINATION",
                error_details="Page must be >= 1, limit must be between 1 and 100"
            ).dict()), 400
        
        # Get patients with pagination
        patients_list = list(patients_db.values())
        total = len(patients_list)
        
        # Handle empty results
        if total == 0:
            response = PaginatedResponse(
                message="No patients found",
                data=[],
                total=0,
                page=1,
                limit=limit,
                total_pages=0,
                has_next=False,
                has_prev=False,
                timestamp=datetime.now()
            )
            return jsonify(response.dict()), 200
        
        # Calculate pagination
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_patients = patients_list[start_idx:end_idx]
        
        # Ensure total_pages is at least 1 when there are items
        total_pages = max(1, (total + limit - 1) // limit)
        
        response = PaginatedResponse(
            message="Patients retrieved successfully",
            data=paginated_patients,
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
            message="Failed to retrieve patients",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@patients_bp.route('/', methods=['POST'])
def create_patient():
    """Create a new patient."""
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
        
        # Validate patient data using Pydantic
        patient_create = PatientCreate(**data)
        
        # Create patient with ID and timestamps
        patient = Patient(
            id=str(uuid.uuid4()),
            **patient_create.dict(),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # Store patient
        patients_db[patient.id] = patient
        
        response = SuccessResponse(
            message="Patient created successfully",
            data=patient,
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
            error_details="Invalid patient data provided",
            field_errors=field_errors,
            timestamp=datetime.now()
        ).dict()), 400
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to create patient",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@patients_bp.route('/<patient_id>', methods=['GET'])
def get_patient(patient_id: str):
    """Get a specific patient by ID."""
    try:
        patient = patients_db.get(patient_id)
        if not patient:
            return jsonify(ErrorResponse(
                success=False,
                message="Patient not found",
                error_code="PATIENT_NOT_FOUND",
                error_details=f"Patient with ID {patient_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        response = SuccessResponse(
            message="Patient retrieved successfully",
            data=patient,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve patient",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@patients_bp.route('/<patient_id>', methods=['PUT'])
def update_patient(patient_id: str):
    """Update an existing patient."""
    try:
        patient = patients_db.get(patient_id)
        if not patient:
            return jsonify(ErrorResponse(
                success=False,
                message="Patient not found",
                error_code="PATIENT_NOT_FOUND",
                error_details=f"Patient with ID {patient_id} does not exist",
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
        patient_update = PatientUpdate(**data)
        
        # Update patient fields
        update_data = patient_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(patient, field, value)
        
        patient.updated_at = datetime.now()
        
        response = SuccessResponse(
            message="Patient updated successfully",
            data=patient,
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
            error_details="Invalid patient data provided",
            field_errors=field_errors,
            timestamp=datetime.now()
        ).dict()), 400
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to update patient",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@patients_bp.route('/<patient_id>', methods=['DELETE'])
def delete_patient(patient_id: str):
    """Delete a patient."""
    try:
        patient = patients_db.get(patient_id)
        if not patient:
            return jsonify(ErrorResponse(
                success=False,
                message="Patient not found",
                error_code="PATIENT_NOT_FOUND",
                error_details=f"Patient with ID {patient_id} does not exist",
                timestamp=datetime.now()
            ).dict()), 404
        
        # Delete patient
        del patients_db[patient_id]
        
        response = SuccessResponse(
            message="Patient deleted successfully",
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to delete patient",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@patients_bp.route('/search', methods=['GET'])
def search_patients():
    """Search patients by name or symptoms."""
    try:
        query = request.args.get('q', '').strip()
        if not query:
            return jsonify(ErrorResponse(
                success=False,
                message="Search query is required",
                error_code="MISSING_QUERY",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Simple search implementation (replace with proper search in production)
        results = []
        query_lower = query.lower()
        
        for patient in patients_db.values():
            # Search in name
            if query_lower in patient.name.lower():
                results.append(patient)
                continue
            
            # Search in medical history
            if patient.medical_history and query_lower in patient.medical_history.lower():
                results.append(patient)
                continue
            
            # Search in allergies
            if patient.allergies:
                for allergy in patient.allergies:
                    if query_lower in allergy.lower():
                        results.append(patient)
                        break
        
        response = SuccessResponse(
            message=f"Found {len(results)} patients matching '{query}'",
            data=results,
            total=len(results),
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to search patients",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500 