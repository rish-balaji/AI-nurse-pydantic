from pydantic import BaseModel, Field
from typing import Optional, Any, List, Dict, Union
from datetime import datetime


class APIResponse(BaseModel):
    """Base API response model for consistent structured output."""
    
    success: bool = True
    message: str = "Operation completed successfully"
    data: Optional[Any] = None
    error_code: Optional[str] = None
    timestamp: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Operation completed successfully",
                "data": None,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class SuccessResponse(APIResponse):
    """Success response model."""
    
    success: bool = True
    message: str = "Operation completed successfully"
    data: Optional[Any] = None
    total: Optional[int] = None
    page: Optional[int] = None
    limit: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Patient created successfully",
                "data": {
                    "id": "patient_123",
                    "name": "John Doe",
                    "age": 35
                },
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class ErrorResponse(APIResponse):
    """Error response model with detailed error information."""
    
    success: bool = False
    message: str = "An error occurred"
    error_code: str = Field(..., description="Error code for client handling")
    error_details: Optional[str] = None
    field_errors: Optional[Dict[str, List[str]]] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": False,
                "message": "Validation error occurred",
                "error_code": "VALIDATION_ERROR",
                "error_details": "Invalid patient data provided",
                "field_errors": {
                    "age": ["Age must be between 0 and 150"],
                    "email": ["Invalid email format"]
                },
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class PaginatedResponse(SuccessResponse):
    """Paginated response model for list endpoints."""
    
    total: int = Field(..., ge=0, description="Total number of items")
    page: int = Field(..., ge=1, description="Current page number")
    limit: int = Field(..., ge=1, description="Items per page")
    total_pages: int = Field(..., ge=0, description="Total number of pages")  # Changed from ge=1 to ge=0
    has_next: bool = Field(..., description="Whether there is a next page")
    has_prev: bool = Field(..., description="Whether there is a previous page")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Patients retrieved successfully",
                "data": [
                    {"id": "patient_1", "name": "John Doe"},
                    {"id": "patient_2", "name": "Jane Smith"}
                ],
                "total": 50,
                "page": 1,
                "limit": 10,
                "total_pages": 5,
                "has_next": True,
                "has_prev": False,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class HealthCheckResponse(APIResponse):
    """Health check response model."""
    
    status: str = "healthy"
    version: Optional[str] = None
    uptime: Optional[float] = None
    services: Optional[Dict[str, str]] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Service is healthy",
                "status": "healthy",
                "version": "1.0.0",
                "uptime": 3600.5,
                "services": {
                    "database": "connected",
                    "redis": "connected",
                    "external_api": "connected"
                },
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class SearchResponse(SuccessResponse):
    """Search response model with relevance scores."""
    
    query: str = Field(..., description="Search query used")
    results: List[Dict[str, Any]] = Field(default_factory=list)
    relevance_scores: Optional[List[float]] = None
    search_time_ms: Optional[float] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Search completed successfully",
                "query": "headache",
                "results": [
                    {"id": "patient_1", "name": "John Doe", "symptoms": "headache"}
                ],
                "relevance_scores": [0.95],
                "search_time_ms": 150.5,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        } 