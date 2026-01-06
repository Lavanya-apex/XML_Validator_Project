import pytest
from io import BytesIO


def test_validate_xml_file_success(client, auth_headers):
    """Test successful XML file validation"""
    xml_content = b"<?xml version='1.0'?><root><child>text</child></root>"
    
    response = client.post(
        "/api/v1/validations/file",
        headers=auth_headers,
        files={"file": ("test.xml", BytesIO(xml_content), "application/xml")}
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["status"] in ["success", "failed", "partial"]
    assert data["validation_type"] == "file"
    assert "results" in data


def test_validate_xml_file_malformed(client, auth_headers):
    """Test validation of malformed XML"""
    xml_content = b"<root><child>missing closing tag"
    
    response = client.post(
        "/api/v1/validations/file",
        headers=auth_headers,
        files={"file": ("test.xml", BytesIO(xml_content), "application/xml")}
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "failed"


def test_validate_xml_url(client, auth_headers):
    """Test URL validation"""
    response = client.post(
        "/api/v1/validations/url",
        headers=auth_headers,
        json={"url": "https://www.w3schools.com/xml/note.xml"}
    )
    
    # Note: This will succeed or fail depending on network connectivity
    assert response.status_code == 201
    data = response.json()
    assert data["validation_type"] == "url"


def test_list_validations(client, auth_headers):
    """Test listing validations"""
    response = client.get("/api/v1/validations/", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "items" in data
    assert isinstance(data["items"], list)


def test_get_validation_detail(client, auth_headers):
    """Test getting validation details"""
    # First create a validation
    xml_content = b"<?xml version='1.0'?><root></root>"
    create_response = client.post(
        "/api/v1/validations/file",
        headers=auth_headers,
        files={"file": ("test.xml", BytesIO(xml_content), "application/xml")}
    )
    validation_id = create_response.json()["id"]
    
    # Then get its details
    response = client.get(f"/api/v1/validations/{validation_id}", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == validation_id


def test_delete_validation(client, auth_headers):
    """Test deleting a validation"""
    # First create a validation
    xml_content = b"<?xml version='1.0'?><root></root>"
    create_response = client.post(
        "/api/v1/validations/file",
        headers=auth_headers,
        files={"file": ("test.xml", BytesIO(xml_content), "application/xml")}
    )
    validation_id = create_response.json()["id"]
    
    # Then delete it
    response = client.delete(f"/api/v1/validations/{validation_id}", headers=auth_headers)
    
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/api/v1/validations/{validation_id}", headers=auth_headers)
    assert get_response.status_code == 404


def test_unauthorized_validation(client):
    """Test validation without authentication"""
    xml_content = b"<?xml version='1.0'?><root></root>"
    
    response = client.post(
        "/api/v1/validations/file",
        files={"file": ("test.xml", BytesIO(xml_content), "application/xml")}
    )
    
    assert response.status_code == 401

