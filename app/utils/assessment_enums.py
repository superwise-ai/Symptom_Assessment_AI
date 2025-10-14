"""
Assessment enums for SympAI

This module contains enums for assessment categories and related constants.
"""

from enum import Enum
from typing import List, Dict


class AssessmentCategory(Enum):
    """
    Enum for assessment categories based on the AI prompt structure.
    """
    GENERAL_WELLNESS = "General Wellness"
    ROUTINE_CARE = "Routine Care"
    IMMEDIATE_ATTENTION = "Immediate Attention"
    
    # Legacy categories for backward compatibility
    URGENT_EMERGENCY = "Urgent/Emergency"
    ROUTINE = "Routine"
    GENERAL = "General"
    
    def __str__(self):
        return self.value
    
    @classmethod
    def get_display_name(cls, category: 'AssessmentCategory') -> str:
        """Get display name for UI purposes"""
        display_names = {
            cls.GENERAL_WELLNESS: "General Wellness",
            cls.ROUTINE_CARE: "Routine Care", 
            cls.IMMEDIATE_ATTENTION: "Immediate Attention",
            cls.URGENT_EMERGENCY: "Urgent/Emergency",
            cls.ROUTINE: "Routine",
            cls.GENERAL: "General"
        }
        return display_names.get(category, category.value)
    
    @classmethod
    def get_legacy_mapping(cls) -> Dict[str, 'AssessmentCategory']:
        """Map legacy category strings to new enum values"""
        return {
            "Urgent/Emergency": cls.URGENT_EMERGENCY,
            "Routine": cls.ROUTINE,
            "General": cls.GENERAL,
            "General Wellness": cls.GENERAL_WELLNESS,
            "Routine Care": cls.ROUTINE_CARE,
            "Immediate Attention": cls.IMMEDIATE_ATTENTION
        }
    
    @classmethod
    def from_string(cls, category_str: str) -> 'AssessmentCategory':
        """Convert string to AssessmentCategory enum"""
        category_str = category_str.strip()
        
        # Direct match
        for category in cls:
            if category.value == category_str:
                return category
        
        # Legacy mapping
        legacy_mapping = cls.get_legacy_mapping()
        if category_str in legacy_mapping:
            return legacy_mapping[category_str]
        
        # Default fallback
        return cls.GENERAL


class AssessmentStats:
    """
    Constants for assessment statistics keys.
    """
    TOTAL_ASSESSMENTS = "total_assessments"
    URGENT_COUNT = "urgent_count"
    ROUTINE_COUNT = "routine_count"
    GENERAL_COUNT = "general_count"
    LAST_ASSESSMENT_TIME = "last_assessment_time"
