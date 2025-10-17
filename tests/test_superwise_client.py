"""
Tests for Superwise API client module
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import requests
from utils.superwise_client import call_superwise_api


class TestSuperwiseClient:
    """Test cases for Superwise API client"""
    
    @patch('utils.superwise_client.requests.post')
    @patch('utils.superwise_client.get_superwise_headers')
    @patch('utils.superwise_client.get_assessment_endpoint')
    def test_call_superwise_api_success(self, mock_endpoint, mock_headers, mock_post, 
                                       sample_symptoms, sample_patient_context, mock_api_response):
        """Test successful API call"""
        # Setup mocks
        mock_headers.return_value = {"Authorization": "Bearer test_token"}
        mock_endpoint.return_value = "https://api.superwise.ai/test"
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_api_response
        mock_post.return_value = mock_response
        
        # Call function
        result = call_superwise_api(sample_symptoms, sample_patient_context)
        
        # Assertions
        assert result == mock_api_response
        mock_post.assert_called_once()
        call_args = mock_post.call_args
        assert call_args[1]['json']['symptoms'] == sample_symptoms
        assert call_args[1]['json']['patient_context'] == sample_patient_context
    
    @patch('utils.superwise_client.requests.post')
    @patch('utils.superwise_client.get_superwise_headers')
    @patch('utils.superwise_client.get_assessment_endpoint')
    def test_call_superwise_api_error(self, mock_endpoint, mock_headers, mock_post, 
                                    sample_symptoms, mock_api_error_response):
        """Test API call with error response"""
        # Setup mocks
        mock_headers.return_value = {"Authorization": "Bearer test_token"}
        mock_endpoint.return_value = "https://api.superwise.ai/test"
        
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.text = "Internal Server Error"
        mock_post.return_value = mock_response
        
        # Call function
        result = call_superwise_api(sample_symptoms)
        
        # Assertions
        assert "error" in result
        assert "500" in result["error"]
        assert "Internal Server Error" in result["error"]
    
    @patch('utils.superwise_client.requests.post')
    @patch('utils.superwise_client.get_superwise_headers')
    @patch('utils.superwise_client.get_assessment_endpoint')
    def test_call_superwise_api_timeout(self, mock_endpoint, mock_headers, mock_post, sample_symptoms):
        """Test API call timeout handling"""
        # Setup mocks
        mock_headers.return_value = {"Authorization": "Bearer test_token"}
        mock_endpoint.return_value = "https://api.superwise.ai/test"
        mock_post.side_effect = requests.exceptions.Timeout()
        
        # Call function
        result = call_superwise_api(sample_symptoms)
        
        # Assertions
        assert "error" in result
        assert "timed out" in result["error"]
    
    @patch('utils.superwise_client.requests.post')
    @patch('utils.superwise_client.get_superwise_headers')
    @patch('utils.superwise_client.get_assessment_endpoint')
    def test_call_superwise_api_connection_error(self, mock_endpoint, mock_headers, mock_post, sample_symptoms):
        """Test API call connection error handling"""
        # Setup mocks
        mock_headers.return_value = {"Authorization": "Bearer test_token"}
        mock_endpoint.return_value = "https://api.superwise.ai/test"
        mock_post.side_effect = requests.exceptions.ConnectionError()
        
        # Call function
        result = call_superwise_api(sample_symptoms)
        
        # Assertions
        assert "error" in result
        assert "connection" in result["error"].lower()
    
    @patch('utils.superwise_client.requests.post')
    @patch('utils.superwise_client.get_superwise_headers')
    @patch('utils.superwise_client.get_assessment_endpoint')
    def test_call_superwise_api_without_patient_context(self, mock_endpoint, mock_headers, mock_post, 
                                                      sample_symptoms, mock_api_response):
        """Test API call without patient context"""
        # Setup mocks
        mock_headers.return_value = {"Authorization": "Bearer test_token"}
        mock_endpoint.return_value = "https://api.superwise.ai/test"
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_api_response
        mock_post.return_value = mock_response
        
        # Call function without patient context
        result = call_superwise_api(sample_symptoms)
        
        # Assertions
        assert result == mock_api_response
        call_args = mock_post.call_args
        assert call_args[1]['json']['patient_context'] == {}
