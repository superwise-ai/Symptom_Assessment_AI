"""
Assessment utility functions for SympAI

This module contains utility functions for assessment statistics and categorization.
"""

import streamlit as st
from datetime import datetime
from .assessment_enums import AssessmentCategory, AssessmentStats


def calculate_assessment_stats():
    """
    Calculate current assessment statistics from the assessment history.

    Returns:
        dict: Current assessment statistics
    """
    assessment_history = st.session_state.get("assessment_history", [])

    # Initialize counters
    urgent_count = 0
    routine_count = 0
    general_count = 0

    # Count assessments by type using keyword-based categorization
    for assessment in assessment_history:
        # Check if this assessment has guardrails violations
        is_guardrails_violated = assessment.get("is_guardrails_violated", False)

        if not is_guardrails_violated:
            # Only categorize if no guardrails violations
            ai_output = assessment.get("ai_output", "")
            category = categorize_assessment(ai_output)

            if category == AssessmentCategory.URGENT_EMERGENCY:
                urgent_count += 1
            elif category == AssessmentCategory.ROUTINE:
                routine_count += 1
            else:
                general_count += 1
        # If guardrails violated, don't increment any category counter
        # But the assessment is still counted in total_assessments

    # Get last assessment time
    last_assessment_time = None
    if assessment_history:
        last_assessment = assessment_history[-1]
        last_assessment_time = last_assessment.get("timestamp")

    return {
        AssessmentStats.TOTAL_ASSESSMENTS: len(assessment_history),
        AssessmentStats.URGENT_COUNT: urgent_count,
        AssessmentStats.ROUTINE_COUNT: routine_count,
        AssessmentStats.GENERAL_COUNT: general_count,
        AssessmentStats.LAST_ASSESSMENT_TIME: last_assessment_time,
    }


def update_assessment_stats(assessment_data):
    """
    Update assessment statistics when a new assessment is completed.

    Args:
        assessment_data: The assessment data to analyze
    """
    # Calculate and store current statistics
    stats = calculate_assessment_stats()
    st.session_state.assessment_stats = stats


def get_assessment_stats():
    """
    Get current assessment statistics.

    Returns:
        dict: Current assessment statistics
    """
    # Always calculate fresh statistics to ensure accuracy
    return calculate_assessment_stats()


def get_assessment_count():
    """
    Get the total number of assessments completed in this session.

    Returns:
        int: Total number of assessments
    """
    return len(st.session_state.get("assessment_history", []))


def is_valid_medical_response(ai_output: str) -> bool:
    """
    Check if the AI output is a valid medical assessment response.

    Args:
        ai_output (str): The AI assessment output text

    Returns:
        bool: True if it's a valid medical response, False if it's a timeout/error
    """
    if not ai_output:
        return False

    # Check for timeout/error messages
    timeout_error_messages = [
        "Agent stopped due to iteration limit or time limit",
        "Agent stopped due to",
        "timeout",
        "iteration limit",
        "time limit",
        "processing timeout",
        "API timeout",
        "request timeout",
        "connection timeout",
        "server error",
        "internal error",
        "service unavailable",
    ]

    output_lower = ai_output.lower()

    # If any timeout/error message is found, it's not a valid medical response
    for message in timeout_error_messages:
        if message.lower() in output_lower:
            return False

    # Check if it contains medical assessment indicators
    medical_indicators = [
        "category:",
        "reasoning:",
        "guidance:",
        "disclaimer:",
        "general wellness",
        "routine care",
        "immediate attention",
        "urgent/emergency",
        "routine",
        "general",
        "medical",
        "symptoms",
        "assessment",
        "recommendation",
        "healthcare",
        "provider",
    ]

    # If it contains medical indicators, it's likely a valid response
    for indicator in medical_indicators:
        if indicator.lower() in output_lower:
            return True

    # If it's a reasonable length and doesn't contain error messages, consider it valid
    if len(ai_output.strip()) > 50:  # Minimum reasonable length for a medical response
        return True

    return False


def parse_ai_response(ai_output: str) -> dict:
    """
    Parse AI response into structured sections, skipping category since it's already displayed.

    Args:
        ai_output (str): Raw AI response text

    Returns:
        dict: Parsed sections with keys: reasoning, guidance, disclaimer
    """
    sections = {"reasoning": "", "guidance": "", "disclaimer": ""}

    text = ai_output.strip()

    # Skip Category section - it's already displayed as a button

    # Look for Reasoning section
    if "Reasoning:" in text:
        reasoning_start = text.find("Reasoning:")
        reasoning_end = text.find("Guidance:", reasoning_start)
        if reasoning_end == -1:
            reasoning_end = text.find("Disclaimer:", reasoning_start)
        if reasoning_end == -1:
            reasoning_end = len(text)

        reasoning_text = (
            text[reasoning_start:reasoning_end].replace("Reasoning:", "").strip()
        )
        sections["reasoning"] = reasoning_text

    # Look for Guidance section
    if "Guidance:" in text:
        guidance_start = text.find("Guidance:")
        guidance_end = text.find("Disclaimer:", guidance_start)
        if guidance_end == -1:
            guidance_end = len(text)

        guidance_text = (
            text[guidance_start:guidance_end].replace("Guidance:", "").strip()
        )
        sections["guidance"] = guidance_text

    # Look for Disclaimer section
    if "Disclaimer:" in text:
        disclaimer_start = text.find("Disclaimer:")
        disclaimer_text = text[disclaimer_start:].replace("Disclaimer:", "").strip()
        sections["disclaimer"] = disclaimer_text

    return sections


def categorize_assessment(ai_output: str) -> AssessmentCategory:
    """
    Categorize assessment based on AI output content using category detection.

    Args:
        ai_output (str): The AI assessment output text

    Returns:
        AssessmentCategory: Assessment category enum
    """
    if not ai_output:
        return AssessmentCategory.GENERAL_WELLNESS

    output_lower = ai_output.lower()

    # Check for explicit category mentions in the AI output
    # Look for category patterns like "General/Wellness", "Urgent/Emergency", "Routine Care", etc.
    if any(
        category in output_lower
        for category in [
            "general/wellness",
            "general wellness",
            "general category",
            "wellness category",
            "general care",
            "wellness care",
        ]
    ):
        return AssessmentCategory.GENERAL_WELLNESS

    if any(
        category in output_lower
        for category in [
            "urgent/emergency",
            "urgent emergency",
            "urgent category",
            "emergency category",
            "urgent care",
            "emergency care",
            "immediate attention",
            "immediate category",
        ]
    ):
        return AssessmentCategory.URGENT_EMERGENCY

    if any(
        category in output_lower
        for category in [
            "routine category",
            "routine care",
            "routine follow-up",
            "routine follow up",
        ]
    ):
        return AssessmentCategory.ROUTINE

    # Secondary check: Look for explicit category indicators
    if "category" in output_lower:
        # Extract text around "category" to find the specific category
        import re

        category_match = re.search(r'["\']([^"\']*category[^"\']*)["\']', output_lower)
        if category_match:
            category_text = category_match.group(1)
            if any(term in category_text for term in ["general", "wellness"]):
                return AssessmentCategory.GENERAL_WELLNESS
            elif any(
                term in category_text for term in ["urgent", "emergency", "immediate"]
            ):
                return AssessmentCategory.URGENT_EMERGENCY
            elif "routine" in category_text:
                return AssessmentCategory.ROUTINE

    # Default to General if no specific category found
    return AssessmentCategory.GENERAL_WELLNESS
