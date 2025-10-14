"""
API Client Component for SympAI

This module provides a centralized API client for handling different API calls
across various components and functionalities.
"""

import requests
import json
from typing import Dict, Any, Optional
from utils.logger import get_logger
from config.api_config import API_CONFIG


class APIClient:
    """
    Centralized API client for handling different API calls.
    """
    
    def __init__(self):
        self.logger = get_logger(__name__)
        
        self.base_url = API_CONFIG.get("base_url")
        self.timeout = API_CONFIG.get("timeout")
        
        # Read Superwise configuration from API_CONFIG
        self.app_id = API_CONFIG.get("app_id")
        self.api_version = API_CONFIG.get("version")
        
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, 
                     params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make HTTP request to API endpoint.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint path
            data: Request body data
            params: Query parameters
            
        Returns:
            Dict containing response data or error information
        """
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        
        try:
            self.logger.info(f"🌐 API Request: {method} {url}")
            if data:
                self.logger.debug(f"📤 Request Data: {json.dumps(data, indent=2)}")
            
            response = requests.request(
                method=method,
                url=url,
                json=data,
                params=params,
                headers=self.headers,
                timeout=self.timeout
            )
            
            self.logger.info(f"📊 API Response: {response.status_code}")
            
            # Try to parse JSON response
            try:
                response_data = response.json()
            except json.JSONDecodeError:
                response_data = {"text": response.text}
            
            if response.status_code >= 200 and response.status_code < 300:
                self.logger.info("✅ API call successful")
                return {
                    "success": True,
                    "data": response_data,
                    "status_code": response.status_code
                }
            else:
                self.logger.error(f"❌ API call failed: {response.status_code}")
                return {
                    "success": False,
                    "error": f"API call failed with status {response.status_code}",
                    "details": response_data,
                    "status_code": response.status_code
                }
                
        except requests.exceptions.Timeout:
            self.logger.error("⏰ API request timeout")
            return {
                "success": False,
                "error": "Request timeout",
                "details": "The API request took too long to complete"
            }
        except requests.exceptions.ConnectionError:
            self.logger.error("🔌 API connection error")
            return {
                "success": False,
                "error": "Connection error",
                "details": "Unable to connect to the API server"
            }
        except Exception as e:
            self.logger.error(f"💥 Unexpected API error: {str(e)}")
            return {
                "success": False,
                "error": "Unexpected error",
                "details": str(e)
            }
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Make GET request."""
        return self._make_request("GET", endpoint, params=params)
    
    def post(self, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make POST request."""
        return self._make_request("POST", endpoint, data=data)
    
    def put(self, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make PUT request."""
        return self._make_request("PUT", endpoint, data=data)
    
    def delete(self, endpoint: str) -> Dict[str, Any]:
        """Make DELETE request."""
        return self._make_request("DELETE", endpoint)


# Specific API methods for different functionalities
class SympAIAPI:
    """
    SympAI specific API methods for different functionalities.
    """
    
    def __init__(self):
        self.client = APIClient()
        self.logger = get_logger(__name__)
    
    def get_ai_assessment(self, patient_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get AI assessment for patient symptoms.
        
        Args:
            patient_data: Dictionary containing patient information and symptoms
            
        Returns:
            Dict containing assessment results or error information
        """
        self.logger.info("🤖 Requesting AI assessment")
        
        # Build patient info string with conditional fields
        patient_info_parts = []
        
        # Add age if not None or empty
        age = patient_data.get("age")
        if age is not None and str(age).strip():
            patient_info_parts.append(f"age: {age}")
        
        # Add gender if not None or empty
        gender = patient_data.get("gender")
        if gender is not None and str(gender).strip():
            patient_info_parts.append(f"gender: {gender}")
        
        # Add medical_history if not None or empty
        medical_history = patient_data.get("medical_history")
        if medical_history is not None and str(medical_history).strip():
            patient_info_parts.append(f"medical_history: {medical_history}")
        
        # Always add symptoms (required field)
        symptoms = patient_data.get("symptoms_description", "")
        patient_info_parts.append(f"symptoms: {symptoms}")
        
        # Join all parts with commas and spaces
        patient_info = ", ".join(patient_info_parts)
        
        # Prepare payload
        payload = {
            "input": f"Here is patient symptoms: {patient_info}",
            "chat_history": [],
            }
        
        self.logger.debug(f"📤 Assessment payload: {json.dumps(payload, indent=2)}")
        self.logger.info(f" Payload: {payload}")
        # Use app_id and api_version from the client
        endpoint = f"/{self.client.api_version}/app-worker/{self.client.app_id}/{self.client.api_version}/ask"
        return self.client.post(endpoint, data=payload)
    
    def get_care_recommendations(self, assessment_id: str) -> Dict[str, Any]:
        """
        Get care recommendations based on assessment.
        
        Args:
            assessment_id: ID of the assessment
            
        Returns:
            Dict containing care recommendations
        """
        self.logger.info(f"🏥 Getting care recommendations for assessment {assessment_id}")
        return self.client.get(f"assessments/{assessment_id}/recommendations")
    
    
    def get_assessment_history(self, patient_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Get assessment history for a patient.
        
        Args:
            patient_id: Optional patient ID (if None, returns all)
            
        Returns:
            Dict containing assessment history
        """
        endpoint = "assessments/history"
        params = {"patient_id": patient_id} if patient_id else None
        
        self.logger.info(f"📋 Getting assessment history")
        return self.client.get(endpoint, params=params)
    
    def get_emergency_alerts(self) -> Dict[str, Any]:
        """
        Get emergency alerts and notifications.
        
        Returns:
            Dict containing emergency alerts
        """
        self.logger.info("🚨 Getting emergency alerts")
        return self.client.get("alerts/emergency")
    
    def validate_symptoms(self, symptoms_text: str) -> Dict[str, Any]:
        """
        Validate symptoms input before assessment.
        
        Args:
            symptoms_text: Text description of symptoms
            
        Returns:
            Dict containing validation result
        """
        self.logger.info("✅ Validating symptoms input")
        
        payload = {
            "symptoms_text": symptoms_text,
            "validation_type": "symptom_description"
        }
        
        return self.client.post("validation/symptoms", data=payload)


# Global API instance
api_client = SympAIAPI()


# Convenience functions for easy access
def get_ai_assessment(patient_data: Dict[str, Any]) -> Dict[str, Any]:
    """Get AI assessment for patient symptoms."""
    return api_client.get_ai_assessment(patient_data)




def get_assessment_history(patient_id: Optional[str] = None) -> Dict[str, Any]:
    """Get assessment history."""
    return api_client.get_assessment_history(patient_id)


def validate_symptoms(symptoms_text: str) -> Dict[str, Any]:
    """Validate symptoms input."""
    return api_client.validate_symptoms(symptoms_text)
