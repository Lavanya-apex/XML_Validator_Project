from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime


class DashboardMetrics(BaseModel):
    """Dashboard metrics schema"""
    total_validations: int
    successful_validations: int
    failed_validations: int
    success_rate: float
    average_execution_time: float
    validations_today: int
    validations_this_week: int
    validations_this_month: int


class TrendDataPoint(BaseModel):
    """Trend data point schema"""
    date: str
    total: int
    successful: int
    failed: int


class TrendData(BaseModel):
    """Trend data schema"""
    period: str  # '7days', '30days', '90days'
    data: List[TrendDataPoint]


class ErrorPattern(BaseModel):
    """Error pattern schema"""
    error_type: str
    count: int
    percentage: float
    example_message: str


class ErrorAnalysis(BaseModel):
    """Error analysis schema"""
    total_errors: int
    patterns: List[ErrorPattern]

