"""
Superwise API Client for SympAI

This module handles communication with the Superwise Symptom API.
"""

import requests
import streamlit as st
from typing import Dict, Any, Optional
from datetime import datetime
from config.api_config import (
    get_superwise_headers, 
    get_assessment_endpoint, 
    API_TIMEOUT,
    MAX_RETRIES,
    RETRY_DELAY
)
from utils.logger import get_logger


def call_superwise_api(symptoms_text: str, patient_context: Optional[Dict] = None) -> Dict[str, Any]:
    """
    Call Superwise Symptom API for assessment.
    
    Args:
        symptoms_text: Patient's symptom description
        patient_context: Optional patient context (age, gender, etc.)
        
    Returns:
        Dict containing API response or error information
    """
    logger = get_logger(__name__)
    
    try:
        headers = get_superwise_headers()
        endpoint = get_assessment_endpoint()
        
        # Prepare payload
        payload = {
            "symptoms": symptoms_text,
            "patient_context": patient_context or {},
            "timestamp": datetime.now().isoformat(),
            "session_id": st.session_state.get("session_id", "default")
        }
        
        logger.info(f"🤖 Calling Superwise API: {endpoint}")
        logger.info(f"📝 Symptoms: {symptoms_text[:100]}...")
        
        # Make API request
        response = requests.post(
            endpoint,
            json=payload,
            headers=headers,
            timeout=API_TIMEOUT
        )
        
        if response.status_code == 200:
            result = response.json()
            logger.info("✅ Superwise API call successful")
            
            # Store assessment in history
            assessment_record = {
                "timestamp": datetime.now().isoformat(),
                "symptoms": symptoms_text,
                "assessment": result,
                "patient_context": patient_context
            }
            
            if "assessment_history" not in st.session_state:
                st.session_state.assessment_history = []
            
            st.session_state.assessment_history.append(assessment_record)
            
            return result
        else:
            error_msg = f"API Error: {response.status_code} - {response.text}"
            logger.error(f"❌ {error_msg}")
            return {"error": error_msg}
            
    except requests.exceptions.Timeout:
        error_msg = "API request timed out. Please try again."
        logger.error(f"⏰ {error_msg}")
        return {"error": error_msg}
        
    except requests.exceptions.ConnectionError:
        error_msg = "Unable to connect to Superwise API. Please check your connection."
        logger.error(f"🔌 {error_msg}")
        return {"error": error_msg}
        
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        logger.error(f"💥 {error_msg}")
        return {"error": error_msg}


def validate_symptoms_input(symptoms_text: str) -> tuple[bool, str]:
    """
    Validate symptom input before sending to API.
    
    Args:
        symptoms_text: Patient's symptom description
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not symptoms_text or not symptoms_text.strip():
        return False, "Please describe your symptoms."
    
    if len(symptoms_text.strip()) < 10:
        return False, "Please provide more detailed symptom description (at least 10 characters)."
    
    if len(symptoms_text) > 2000:
        return False, "Symptom description is too long. Please keep it under 2000 characters."
    
    return True, ""


