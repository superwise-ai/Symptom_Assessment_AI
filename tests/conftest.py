"""
Pytest configuration and fixtures for Symptom Assessment AI tests
"""

import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))

@pytest.fixture
def mock_streamlit_session():
    """Mock Streamlit session state for testing"""
    with patch('streamlit.session_state') as mock_session:
        mock_session.get.return_value = "test_session"
        mock_session.__contains__ = Mock(return_value=False)
        yield mock_session

@pytest.fixture
def sample_symptoms():
    """Sample symptoms for testing"""
    return "I have a headache and feel nauseous for the past 2 hours"

@pytest.fixture
def sample_patient_context():
    """Sample patient context for testing"""
    return {
        "age": "30s",
        "gender": "not specified"
    }

@pytest.fixture
def mock_api_response():
    """Mock API response for testing"""
    return {
        "category": "Routine Care",
        "reasoning": "These symptoms are common and typically not urgent",
        "guidance": "Monitor symptoms and consider consulting a healthcare provider if they persist",
        "disclaimer": "This is for educational purposes only"
    }

@pytest.fixture
def mock_api_error_response():
    """Mock API error response for testing"""
    return {
        "error": "API Error: 500 - Internal Server Error"
    }
