#from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel


class ValidationBase(BaseModel):
    """Base validation schema"""
    validation_type: str
    source: str


class ValidationCreate(BaseModel):
    """Validation creation schema"""
    validation_type: str
    source: str
    validation_rules: Optional[Dict[str, Any]] = None


class ValidationFileUpload(BaseModel):
    """File upload validation schema"""
    required_elements: Optional[List[str]] = None
    element_types: Optional[Dict[str, str]] = None


# class ValidationURLRequest(BaseModel):
#     """URL validation request schema"""
#     url: HttpUrl
#     required_elements: Optional[List[str]] = None
#     element_types: Optional[Dict[str, str]] = None

class ValidationURLRequest(BaseModel):
    url: str  
    required_elements: Optional[List[str]] = None
    element_types: Optional[Dict[str, str]] = None

class ValidationResult(BaseModel):
    """Validation result schema"""
    id: int
    user_id: int
    validation_type: str
    source: str
    status: str
    results: Dict[str, Any]
    error_details: Optional[Dict[str, Any]] = None
    execution_time: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ValidationListResponse(BaseModel):
    """Validation list response schema"""
    total: int
    page: int
    page_size: int
    items: List[ValidationResult]


class ValidationStats(BaseModel):
    """Validation statistics schema"""
    total_validations: int
    successful_validations: int
    failed_validations: int
    average_execution_time: float
    success_rate: float


