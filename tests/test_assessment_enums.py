"""
Tests for assessment enums module
"""

import pytest
from utils.assessment_enums import AssessmentCategory


class TestAssessmentCategory:
    """Test cases for AssessmentCategory enum"""
    
    def test_enum_values(self):
        """Test that enum values are correct"""
        assert AssessmentCategory.GENERAL_WELLNESS.value == "General Wellness"
        assert AssessmentCategory.ROUTINE_CARE.value == "Routine Care"
        assert AssessmentCategory.IMMEDIATE_ATTENTION.value == "Immediate Attention"
    
    def test_str_representation(self):
        """Test string representation of enum"""
        assert str(AssessmentCategory.GENERAL_WELLNESS) == "General Wellness"
        assert str(AssessmentCategory.ROUTINE_CARE) == "Routine Care"
    
    def test_get_display_name(self):
        """Test display name retrieval"""
        assert AssessmentCategory.get_display_name(AssessmentCategory.GENERAL_WELLNESS) == "General Wellness"
        assert AssessmentCategory.get_display_name(AssessmentCategory.ROUTINE_CARE) == "Routine Care"
        assert AssessmentCategory.get_display_name(AssessmentCategory.IMMEDIATE_ATTENTION) == "Immediate Attention"
    
    def test_from_string_valid(self):
        """Test creating enum from valid string"""
        assert AssessmentCategory.from_string("General Wellness") == AssessmentCategory.GENERAL_WELLNESS
        assert AssessmentCategory.from_string("Routine Care") == AssessmentCategory.ROUTINE_CARE
        assert AssessmentCategory.from_string("Immediate Attention") == AssessmentCategory.IMMEDIATE_ATTENTION
    
    def test_from_string_invalid(self):
        """Test creating enum from invalid string (should return GENERAL as fallback)"""
        result = AssessmentCategory.from_string("Invalid Category")
        assert result == AssessmentCategory.GENERAL
    
    def test_get_legacy_mapping(self):
        """Test legacy category mapping"""
        mapping = AssessmentCategory.get_legacy_mapping()
        assert "General Wellness" in mapping
        assert "Routine Care" in mapping
        assert "Immediate Attention" in mapping
        assert mapping["General Wellness"] == AssessmentCategory.GENERAL_WELLNESS
