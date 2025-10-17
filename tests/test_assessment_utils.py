"""
Tests for assessment utilities module
"""

import pytest
from utils.assessment_utils import (
    is_valid_medical_response,
    parse_ai_response,
    categorize_assessment
)
from utils.assessment_enums import AssessmentCategory


class TestAssessmentUtils:
    """Test cases for assessment utility functions"""
    
    def test_is_valid_medical_response_valid(self):
        """Test valid medical response detection"""
        valid_response = """
        Category: Routine Care
        Reasoning: These symptoms are common and typically not urgent
        Guidance: Monitor symptoms and consider consulting a healthcare provider
        Disclaimer: This is for educational purposes only
        """
        assert is_valid_medical_response(valid_response) is True
    
    def test_is_valid_medical_response_invalid(self):
        """Test invalid medical response detection (timeout/error messages)"""
        invalid_response = "Agent stopped due to iteration limit or time limit"
        assert is_valid_medical_response(invalid_response) is False
    
    def test_parse_ai_response_complete(self):
        """Test parsing complete AI response"""
        ai_output = """
        Category: Routine Care
        Reasoning: These symptoms are common and typically not urgent
        Guidance: Monitor symptoms and consider consulting a healthcare provider
        Disclaimer: This is for educational purposes only
        """
        
        result = parse_ai_response(ai_output)
        
        assert "reasoning" in result
        assert "guidance" in result
        assert "disclaimer" in result
        assert "These symptoms are common" in result["reasoning"]
        assert "Monitor symptoms" in result["guidance"]
        assert "educational purposes" in result["disclaimer"]
    
    def test_parse_ai_response_partial(self):
        """Test parsing partial AI response"""
        ai_output = """
        Category: Routine Care
        Reasoning: These symptoms are common
        """
        
        result = parse_ai_response(ai_output)
        
        assert result["reasoning"] == "These symptoms are common"
        assert result["guidance"] == ""
        assert result["disclaimer"] == ""
    
    def test_categorize_assessment_routine_care(self):
        """Test categorization for routine care"""
        ai_output = "Category: Routine Care\nReasoning: Test"
        result = categorize_assessment(ai_output)
        assert result == AssessmentCategory.ROUTINE
    
    def test_categorize_assessment_general_wellness(self):
        """Test categorization for general wellness"""
        ai_output = "Category: General Wellness\nReasoning: Test"
        result = categorize_assessment(ai_output)
        assert result == AssessmentCategory.GENERAL_WELLNESS
    
    def test_categorize_assessment_immediate_attention(self):
        """Test categorization for immediate attention"""
        ai_output = "Category: Immediate Attention\nReasoning: Test"
        result = categorize_assessment(ai_output)
        assert result == AssessmentCategory.URGENT_EMERGENCY
    
    def test_categorize_assessment_legacy(self):
        """Test categorization with legacy categories"""
        ai_output = "Category: Urgent/Emergency\nReasoning: Test"
        result = categorize_assessment(ai_output)
        assert result == AssessmentCategory.URGENT_EMERGENCY
