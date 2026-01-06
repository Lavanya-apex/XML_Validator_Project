from sqlalchemy.orm import Session
from sqlalchemy import func, case
from datetime import datetime, timedelta
from typing import Dict, Any, List
from app.models.validation import Validation


class AnalyticsService:
    """Service for analytics and reporting"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_dashboard_metrics(self, user_id: int) -> Dict[str, Any]:
        """Get dashboard metrics for a user"""
        # Total validations
        total = self.db.query(func.count(Validation.id))\
            .filter(Validation.user_id == user_id).scalar() or 0
        
        # Successful validations
        successful = self.db.query(func.count(Validation.id))\
            .filter(Validation.user_id == user_id, Validation.status == 'success').scalar() or 0
        
        # Failed validations
        failed = self.db.query(func.count(Validation.id))\
            .filter(Validation.user_id == user_id, Validation.status == 'failed').scalar() or 0
        
        # Success rate
        success_rate = (successful / total * 100) if total > 0 else 0
        
        # Average execution time
        avg_time = self.db.query(func.avg(Validation.execution_time))\
            .filter(Validation.user_id == user_id).scalar() or 0
        
        # Validations today
        today = datetime.utcnow().date()
        validations_today = self.db.query(func.count(Validation.id))\
            .filter(
                Validation.user_id == user_id,
                func.date(Validation.created_at) == today
            ).scalar() or 0
        
        # Validations this week
        week_ago = datetime.utcnow() - timedelta(days=7)
        validations_week = self.db.query(func.count(Validation.id))\
            .filter(
                Validation.user_id == user_id,
                Validation.created_at >= week_ago
            ).scalar() or 0
        
        # Validations this month
        month_ago = datetime.utcnow() - timedelta(days=30)
        validations_month = self.db.query(func.count(Validation.id))\
            .filter(
                Validation.user_id == user_id,
                Validation.created_at >= month_ago
            ).scalar() or 0
        
        return {
            'total_validations': total,
            'successful_validations': successful,
            'failed_validations': failed,
            'success_rate': round(success_rate, 2),
            'average_execution_time': round(avg_time, 3),
            'validations_today': validations_today,
            'validations_this_week': validations_week,
            'validations_this_month': validations_month
        }
    
    def get_trend_data(self, user_id: int, period: str = '7days') -> Dict[str, Any]:
        """Get trend data for specified period"""
        days = {'7days': 7, '30days': 30, '90days': 90}.get(period, 7)
        start_date = datetime.utcnow() - timedelta(days=days)
        
        # Query validations grouped by date
        results = self.db.query(
            func.date(Validation.created_at).label('date'),
            func.count(Validation.id).label('total'),
            func.sum(case((Validation.status == 'success', 1), else_=0)).label('successful'),
            func.sum(case((Validation.status == 'failed', 1), else_=0)).label('failed')
        ).filter(
            Validation.user_id == user_id,
            Validation.created_at >= start_date
        ).group_by(
            func.date(Validation.created_at)
        ).order_by(
            func.date(Validation.created_at)
        ).all()
        
        data = [
            {
                'date': str(row.date),
                'total': row.total,
                'successful': row.successful or 0,
                'failed': row.failed or 0
            }
            for row in results
        ]
        
        return {
            'period': period,
            'data': data
        }
    
    def get_error_analysis(self, user_id: int) -> Dict[str, Any]:
        """Analyze error patterns"""
        # Get failed validations
        failed_validations = self.db.query(Validation)\
            .filter(
                Validation.user_id == user_id,
                Validation.status.in_(['failed', 'partial'])
            ).limit(1000).all()
        
        error_patterns = {}
        total_errors = len(failed_validations)
        
        for validation in failed_validations:
            if validation.error_details:
                for error_type, message in validation.error_details.items():
                    if error_type not in error_patterns:
                        error_patterns[error_type] = {
                            'count': 0,
                            'example': str(message)
                        }
                    error_patterns[error_type]['count'] += 1
        
        patterns = [
            {
                'error_type': error_type,
                'count': data['count'],
                'percentage': round(data['count'] / total_errors * 100, 2) if total_errors > 0 else 0,
                'example_message': data['example']
            }
            for error_type, data in sorted(error_patterns.items(), key=lambda x: x[1]['count'], reverse=True)
        ]
        
        return {
            'total_errors': total_errors,
            'patterns': patterns
        }

