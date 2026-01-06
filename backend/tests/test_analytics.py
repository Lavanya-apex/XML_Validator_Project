import pytest


def test_get_dashboard_metrics(client, auth_headers):
    """Test getting dashboard metrics"""
    response = client.get("/api/v1/analytics/dashboard", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "total_validations" in data
    assert "successful_validations" in data
    assert "failed_validations" in data
    assert "success_rate" in data
    assert "average_execution_time" in data


def test_get_trends(client, auth_headers):
    """Test getting trend data"""
    response = client.get("/api/v1/analytics/trends?period=7days", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "period" in data
    assert "data" in data
    assert isinstance(data["data"], list)


def test_get_error_analysis(client, auth_headers):
    """Test getting error analysis"""
    response = client.get("/api/v1/analytics/errors", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "total_errors" in data
    assert "patterns" in data
    assert isinstance(data["patterns"], list)


def test_unauthorized_analytics(client):
    """Test analytics access without authentication"""
    response = client.get("/api/v1/analytics/dashboard")
    assert response.status_code == 401

