from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime


class OuraVitals(BaseModel):
    """Oura Ring vital signs data model."""
    
    heart_rate: Optional[int] = Field(None, ge=30, le=200, description="Current heart rate in BPM")
    heart_rate_variability: Optional[float] = Field(None, ge=0, description="Heart rate variability in ms")
    temperature_deviation: Optional[float] = Field(None, description="Body temperature deviation from baseline")
    respiratory_rate: Optional[int] = Field(None, ge=8, le=40, description="Respiratory rate per minute")
    
    # Sleep data
    sleep_duration: Optional[float] = Field(None, ge=0, le=24, description="Sleep duration in hours")
    sleep_score: Optional[int] = Field(None, ge=0, le=100, description="Sleep quality score (0-100)")
    deep_sleep_duration: Optional[float] = Field(None, ge=0, description="Deep sleep duration in hours")
    rem_sleep_duration: Optional[float] = Field(None, ge=0, description="REM sleep duration in hours")
    
    # Activity data
    steps: Optional[int] = Field(None, ge=0, description="Daily step count")
    calories_active: Optional[int] = Field(None, ge=0, description="Active calories burned")
    readiness_score: Optional[int] = Field(None, ge=0, le=100, description="Readiness score (0-100)")
    
    # Timestamps
    timestamp: Optional[datetime] = None
    data_date: Optional[str] = None
    
    @validator('sleep_duration', 'deep_sleep_duration', 'rem_sleep_duration')
    def validate_sleep_duration(cls, v):
        """Validate sleep duration is reasonable."""
        if v is not None and (v < 0 or v > 24):
            raise ValueError('Sleep duration must be between 0 and 24 hours')
        return v
    
    @validator('steps')
    def validate_steps(cls, v):
        """Validate step count is reasonable."""
        if v is not None and v > 100000:
            raise ValueError('Step count seems unrealistic (over 100,000)')
        return v


class OuraData(BaseModel):
    """Complete Oura Ring data model."""
    
    user_id: Optional[str] = None
    vitals: Optional[OuraVitals] = None
    sleep_data: Optional[Dict[str, Any]] = None
    activity_data: Optional[Dict[str, Any]] = None
    readiness_data: Optional[Dict[str, Any]] = None
    
    # Connection status
    connected: bool = False
    last_sync: Optional[datetime] = None
    data_available: bool = False
    
    # Error handling
    error_message: Optional[str] = None
    sync_status: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user_123",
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
                    "timestamp": "2024-01-15T10:30:00Z",
                    "data_date": "2024-01-15"
                },
                "connected": True,
                "last_sync": "2024-01-15T10:30:00Z",
                "data_available": True
            }
        }


class OuraConnectionTest(BaseModel):
    """Model for Oura Ring connection test results."""
    
    success: bool = False
    message: str = "Connection test failed"
    connected: bool = False
    token_valid: bool = False
    data_available: bool = False
    last_sync: Optional[datetime] = None
    error_details: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Oura Ring connected successfully",
                "connected": True,
                "token_valid": True,
                "data_available": True,
                "last_sync": "2024-01-15T10:30:00Z"
            }
        }


class OuraDataResponse(BaseModel):
    """Structured response model for Oura data."""
    
    success: bool = True
    message: str = "Oura data retrieved successfully"
    data: Optional[OuraData] = None
    vitals: Optional[OuraVitals] = None
    connection_status: Optional[OuraConnectionTest] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Oura data retrieved successfully",
                "data": {
                    "user_id": "user_123",
                    "vitals": {
                        "heart_rate": 72,
                        "sleep_duration": 7.5,
                        "steps": 8500,
                        "readiness_score": 78
                    },
                    "connected": True,
                    "data_available": True
                }
            }
        } 