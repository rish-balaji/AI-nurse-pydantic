from flask import Blueprint, request, jsonify
from datetime import datetime
from typing import Dict, Any

from app.models.oura_data import OuraData, OuraVitals, OuraConnectionTest, OuraDataResponse
from app.models.responses import SuccessResponse, ErrorResponse
from config import settings

oura_bp = Blueprint('oura', __name__)

# Mock Oura data (replace with actual Oura API integration)
mock_oura_data = {
    "connected": True,
    "vitals": {
        "heart_rate": 72,
        "heart_rate_variability": 45.2,
        "temperature_deviation": 0.1,
        "respiratory_rate": 16,
        "sleep_duration": 7.5,
        "sleep_score": 85,
        "deep_sleep_duration": 2.1,
        "rem_sleep_duration": 1.8,
        "steps": 8500,
        "calories_active": 450,
        "readiness_score": 78,
        "timestamp": datetime.now(),
        "data_date": datetime.now().strftime("%Y-%m-%d")
    },
    "last_sync": datetime.now(),
    "data_available": True
}


@oura_bp.route('/test_connection', methods=['GET'])
def test_oura_connection():
    """Test Oura Ring connection and token validity."""
    try:
        if not settings.oura_token:
            response = OuraConnectionTest(
                success=False,
                message="Oura token not configured",
                connected=False,
                token_valid=False,
                data_available=False,
                error_details="OURA_TOKEN not set in environment variables"
            )
            return jsonify(response.dict()), 200
        
        # Mock connection test (replace with actual Oura API call)
        response = OuraConnectionTest(
            success=True,
            message="Oura Ring connected successfully",
            connected=True,
            token_valid=True,
            data_available=True,
            last_sync=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        response = OuraConnectionTest(
            success=False,
            message="Failed to test Oura connection",
            connected=False,
            token_valid=False,
            data_available=False,
            error_details=str(e)
        )
        return jsonify(response.dict()), 500


@oura_bp.route('/vitals', methods=['GET'])
def get_oura_vitals():
    """Get Oura Ring vital signs data."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock vitals data (replace with actual Oura API call)
        vitals = OuraVitals(**mock_oura_data["vitals"])
        
        response = OuraDataResponse(
            message="Oura vitals retrieved successfully",
            vitals=vitals,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve Oura vitals",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@oura_bp.route('/data', methods=['GET'])
def get_oura_data():
    """Get complete Oura Ring data."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock complete data (replace with actual Oura API call)
        oura_data = OuraData(
            user_id="user_123",
            vitals=OuraVitals(**mock_oura_data["vitals"]),
            connected=mock_oura_data["connected"],
            last_sync=mock_oura_data["last_sync"],
            data_available=mock_oura_data["data_available"]
        )
        
        response = OuraDataResponse(
            message="Oura data retrieved successfully",
            data=oura_data,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve Oura data",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@oura_bp.route('/heart_rate', methods=['GET'])
def get_heart_rate():
    """Get heart rate data only."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock heart rate data (replace with actual Oura API call)
        heart_rate_data = {
            "heart_rate": mock_oura_data["vitals"]["heart_rate"],
            "heart_rate_variability": mock_oura_data["vitals"]["heart_rate_variability"],
            "timestamp": datetime.now()
        }
        
        response = SuccessResponse(
            message="Heart rate data retrieved successfully",
            data=heart_rate_data,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve heart rate data",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@oura_bp.route('/sleep', methods=['GET'])
def get_sleep_data():
    """Get sleep data only."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock sleep data (replace with actual Oura API call)
        sleep_data = {
            "sleep_duration": mock_oura_data["vitals"]["sleep_duration"],
            "sleep_score": mock_oura_data["vitals"]["sleep_score"],
            "deep_sleep_duration": mock_oura_data["vitals"]["deep_sleep_duration"],
            "rem_sleep_duration": mock_oura_data["vitals"]["rem_sleep_duration"],
            "timestamp": datetime.now()
        }
        
        response = SuccessResponse(
            message="Sleep data retrieved successfully",
            data=sleep_data,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve sleep data",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@oura_bp.route('/activity', methods=['GET'])
def get_activity_data():
    """Get activity data only."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock activity data (replace with actual Oura API call)
        activity_data = {
            "steps": mock_oura_data["vitals"]["steps"],
            "calories_active": mock_oura_data["vitals"]["calories_active"],
            "readiness_score": mock_oura_data["vitals"]["readiness_score"],
            "timestamp": datetime.now()
        }
        
        response = SuccessResponse(
            message="Activity data retrieved successfully",
            data=activity_data,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to retrieve activity data",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500


@oura_bp.route('/sync', methods=['POST'])
def sync_oura_data():
    """Manually sync Oura Ring data."""
    try:
        if not settings.oura_token:
            return jsonify(ErrorResponse(
                success=False,
                message="Oura token not configured",
                error_code="OURA_NOT_CONFIGURED",
                error_details="OURA_TOKEN not set in environment variables",
                timestamp=datetime.now()
            ).dict()), 400
        
        # Mock sync operation (replace with actual Oura API call)
        sync_result = {
            "success": True,
            "last_sync": datetime.now(),
            "data_points_synced": 24,
            "sync_duration_ms": 1500
        }
        
        response = SuccessResponse(
            message="Oura data synced successfully",
            data=sync_result,
            timestamp=datetime.now()
        )
        
        return jsonify(response.dict()), 200
        
    except Exception as e:
        return jsonify(ErrorResponse(
            success=False,
            message="Failed to sync Oura data",
            error_code="INTERNAL_ERROR",
            error_details=str(e),
            timestamp=datetime.now()
        ).dict()), 500 