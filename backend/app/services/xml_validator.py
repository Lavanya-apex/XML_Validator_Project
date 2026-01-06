import sys
import os
import time
from typing import Dict, Any, Optional, List
from sqlalchemy.orm import Session
from lxml import etree as ET
import requests

# Add pythonDataValidationScripts to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../pythonDataValidationScipts/pythonScripts/src'))

from utils.xml_utils import validate_xml, check_required_elements, validate_element_data_types
from app.models.validation import Validation


class XMLValidatorService:
    """Service for XML validation with database persistence"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def validate_file(
        self,
        user_id: int,
        file_content: str,
        filename: str,
        required_elements: Optional[List[str]] = None,
        element_types: Optional[Dict[str, type]] = None
    ) -> Validation:
        """Validate XML file and store results"""
        start_time = time.time()
        results = {}
        error_details = {}
        status = "success"
        
        try:
            # Basic well-formed validation
            is_valid = validate_xml(file_content, source_name=filename)
            results['is_well_formed'] = is_valid
            
            if not is_valid:
                status = "failed"
                error_details['message'] = "XML is not well-formed"
            else:
                # Check required elements if specified
                if required_elements:
                    elements_valid = check_required_elements(file_content, required_elements, source_name=filename)
                    results['required_elements_present'] = elements_valid
                    if not elements_valid:
                        status = "partial"
                        error_details['required_elements'] = "Some required elements are missing"
                
                # Validate element data types if specified
                if element_types:
                    # Convert string type names to actual types
                    type_map = {'int': int, 'float': float, 'str': str}
                    converted_types = {k: type_map.get(v, str) if isinstance(v, str) else v 
                                     for k, v in element_types.items()}
                    
                    types_valid = validate_element_data_types(file_content, converted_types, source_name=filename)
                    results['element_types_valid'] = types_valid
                    if not types_valid:
                        status = "partial" if status == "success" else status
                        error_details['element_types'] = "Some elements have incorrect data types"
                
                # Extract some metadata
                try:
                    root = ET.fromstring(file_content.encode('utf-8'))
                    results['root_element'] = root.tag
                    results['element_count'] = len(root.findall('.//*'))
                except Exception:
                    pass
        
        except Exception as e:
            status = "failed"
            error_details['exception'] = str(e)
            results['error'] = str(e)
        
        execution_time = time.time() - start_time
        
        # Store in database
        validation = Validation(
            user_id=user_id,
            validation_type='file',
            source=filename,
            status=status,
            results=results,
            error_details=error_details if error_details else None,
            execution_time=execution_time
        )
        self.db.add(validation)
        self.db.commit()
        self.db.refresh(validation)
        
        return validation
    def validate_url(
        self,
        user_id: int,
        url: str,
        required_elements: Optional[List[str]] = None,
        element_types: Optional[Dict[str, Any]] = None
    ) -> Validation:
        """Validate XML from URL OR local file path and store results"""
        import requests
        import os
        start_time = time.time()
        results = {}
        error_details = {}
        status = "success"
        
        try:
            # 1. Check if it is a web URL or a local file path
            if url.startswith(('http://', 'https://')):
                # It's a web URL
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                xml_content = response.text
                results['source_type'] = "web_url"
            else:
                # It's a local file path (C:/Users/...)
                # Remove quotes if the user pasted them by accident
                clean_path = url.strip('"').strip("'")
                if not os.path.exists(clean_path):
                    raise FileNotFoundError(f"Local file not found at: {clean_path}")
                
                with open(clean_path, 'r', encoding='utf-8') as f:
                    xml_content = f.read()
                results['source_type'] = "local_path"
            
            results['fetch_successful'] = True
            
            # 2. Validate the XML content (Keep your existing validation logic below)
            is_valid = validate_xml(xml_content, source_name=url)
            results['is_well_formed'] = is_valid
            
            if not is_valid:
                status = "failed"
                error_details['message'] = "XML is not well-formed"
            else:
                # Check required elements if specified
                if required_elements:
                    elements_valid = check_required_elements(xml_content, required_elements, source_name=url)
                    results['required_elements_present'] = elements_valid
                    if not elements_valid:
                        status = "partial"
                
                # Validate element data types if specified
                if element_types:
                    type_map = {'int': int, 'float': float, 'str': str}
                    converted_types = {k: type_map.get(v, str) if isinstance(v, str) else v 
                                     for k, v in element_types.items()}
                    types_valid = validate_element_data_types(xml_content, converted_types, source_name=url)
                    results['element_types_valid'] = types_valid
                    if not types_valid:
                        status = "partial" if status == "success" else status
        
        except (requests.RequestException, FileNotFoundError, IOError) as e:
            status = "failed"
            error_details['fetch_error'] = str(e)
            results['fetch_successful'] = False
        except Exception as e:
            status = "failed"
            error_details['exception'] = str(e)
        
        # ... (rest of your database storage code remains the same)
        execution_time = time.time() - start_time
        validation = Validation(
            user_id=user_id,
            validation_type='url',
            source=url,
            status=status,
            results=results,
            error_details=error_details if error_details else None,
            execution_time=execution_time
        )
        self.db.add(validation)
        self.db.commit()
        self.db.refresh(validation)
        return validation
    
    
    def validate_batch_excel(
        self,
        user_id: int,
        file_content: bytes,
        filename: str
    ) -> Validation:
        """Validate XML test cases from Excel file"""
        import pandas as pd
        from io import BytesIO
        
        start_time = time.time()
        results = {}
        error_details = {}
        status = "success"
        
        try:
            # Read Excel file
            df = pd.read_excel(BytesIO(file_content))
            
            if 'xml_content' not in df.columns or 'expected_result' not in df.columns:
                raise ValueError("Excel must contain 'xml_content' and 'expected_result' columns")
            
            test_results = []
            passed = 0
            failed = 0
            
            for idx, row in df.iterrows():
                xml_content = row['xml_content']
                expected = bool(row['expected_result'])
                
                is_valid = validate_xml(str(xml_content), source_name=f"Row {idx + 2}")
                actual = is_valid
                
                test_results.append({
                    'row': idx + 2,
                    'expected': expected,
                    'actual': actual,
                    'passed': expected == actual
                })
                
                if expected == actual:
                    passed += 1
                else:
                    failed += 1
            
            results['total_tests'] = len(test_results)
            results['passed'] = passed
            results['failed'] = failed
            results['test_results'] = test_results
            results['success_rate'] = (passed / len(test_results)) * 100 if test_results else 0
            
            if failed > 0:
                status = "partial"
        
        except Exception as e:
            status = "failed"
            error_details['exception'] = str(e)
            results['error'] = str(e)
        
        execution_time = time.time() - start_time
        
        validation = Validation(
            user_id=user_id,
            validation_type='batch',
            source=filename,
            status=status,
            results=results,
            error_details=error_details if error_details else None,
            execution_time=execution_time
        )
        self.db.add(validation)
        self.db.commit()
        self.db.refresh(validation)
        
        return validation

