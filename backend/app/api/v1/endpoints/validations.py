from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import Optional, List
import json

from app.db.session import get_db
from app.models.user import User
from app.models.validation import Validation
from app.schemas.validation import (
    ValidationResult,
    ValidationListResponse,
    ValidationFileUpload,
    ValidationURLRequest
)
from app.core.security import get_current_user
from app.services.xml_validator import XMLValidatorService
from app.core.config import settings

router = APIRouter()


@router.post("/file", response_model=ValidationResult, status_code=status.HTTP_201_CREATED)
async def validate_file(
    file: UploadFile = File(...),
    required_elements: Optional[str] = Form(None),
    element_types: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Upload and validate XML file"""
    # Check file extension
    if not file.filename.endswith('.xml'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only XML files are allowed"
        )
    
    # Read file content
    content = await file.read()
    
    # Check file size
    if len(content) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE} bytes"
        )
    
    # Parse optional parameters
    required_elem_list = json.loads(required_elements) if required_elements else None
    element_type_dict = json.loads(element_types) if element_types else None
    
    # Validate
    validator = XMLValidatorService(db)
    validation = validator.validate_file(
        user_id=current_user.id,
        file_content=content.decode('utf-8'),
        filename=file.filename,
        required_elements=required_elem_list,
        element_types=element_type_dict
    )
    
    return validation


@router.post("/url", response_model=ValidationResult, status_code=status.HTTP_201_CREATED)
def validate_url(
    request: ValidationURLRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Validate XML from URL"""
    validator = XMLValidatorService(db)
    validation = validator.validate_url(
        user_id=current_user.id,
        url=str(request.url),
        required_elements=request.required_elements,
        element_types=request.element_types
    )
    
    return validation


@router.post("/excel-batch", response_model=ValidationResult, status_code=status.HTTP_201_CREATED)
async def validate_excel_batch(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Upload Excel file with batch test cases"""
    # Check file extension
    if not (file.filename.endswith('.xlsx') or file.filename.endswith('.xls')):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only Excel files (.xlsx, .xls) are allowed"
        )
    
    # Read file content
    content = await file.read()
    
    # Check file size
    if len(content) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum allowed size"
        )
    
    # Validate
    validator = XMLValidatorService(db)
    validation = validator.validate_batch_excel(
        user_id=current_user.id,
        file_content=content,
        filename=file.filename
    )
    
    return validation


@router.get("/", response_model=ValidationListResponse)
def list_validations(
    page: int = 1,
    page_size: int = 50,
    status_filter: Optional[str] = None,
    validation_type: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List validations with pagination and filters"""
    # Validate page_size
    if page_size > settings.MAX_PAGE_SIZE:
        page_size = settings.MAX_PAGE_SIZE
    
    # Build query
    query = db.query(Validation).filter(Validation.user_id == current_user.id)
    
    # Apply filters
    if status_filter:
        query = query.filter(Validation.status == status_filter)
    if validation_type:
        query = query.filter(Validation.validation_type == validation_type)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * page_size
    validations = query.order_by(Validation.created_at.desc())\
        .offset(offset)\
        .limit(page_size)\
        .all()
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": validations
    }


@router.get("/{validation_id}", response_model=ValidationResult)
def get_validation(
    validation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get validation details by ID"""
    validation = db.query(Validation).filter(
        Validation.id == validation_id,
        Validation.user_id == current_user.id
    ).first()
    
    if not validation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Validation not found"
        )
    
    return validation


@router.delete("/{validation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_validation(
    validation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete validation by ID"""
    validation = db.query(Validation).filter(
        Validation.id == validation_id,
        Validation.user_id == current_user.id
    ).first()
    
    if not validation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Validation not found"
        )
    
    db.delete(validation)
    db.commit()
    
    return None

