from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.analytics import DashboardMetrics, TrendData, ErrorAnalysis
from app.core.security import get_current_user
from app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get("/dashboard", response_model=DashboardMetrics)
def get_dashboard_metrics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get dashboard metrics"""
    analytics = AnalyticsService(db)
    return analytics.get_dashboard_metrics(current_user.id)


@router.get("/trends", response_model=TrendData)
def get_trends(
    period: str = '7days',
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get validation trends for specified period"""
    if period not in ['7days', '30days', '90days']:
        period = '7days'
    
    analytics = AnalyticsService(db)
    return analytics.get_trend_data(current_user.id, period)


@router.get("/errors", response_model=ErrorAnalysis)
def get_error_analysis(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get error pattern analysis"""
    analytics = AnalyticsService(db)
    return analytics.get_error_analysis(current_user.id)

