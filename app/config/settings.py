"""
Configuration Settings for SympAI

This module contains configuration settings and constants for the application.
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent.parent

# Application settings
APP_NAME = "SympAI"
APP_VERSION = "1.0.0"
APP_TAG_LINE = "Intelligent Symptom Assessment Assistant powered by Superwise AI"

# Streamlit configuration
STREAMLIT_CONFIG = {
    "page_title": APP_NAME,
    "page_icon": "🏥",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# API settings
API_CONFIG = {
    "base_url": os.getenv("SUPERWISE_API_URL", "https://api.superwise.ai/v1"),
    "timeout": int(os.getenv("API_TIMEOUT", "30")),
    "retry_attempts": int(os.getenv("API_RETRY_ATTEMPTS", "3")),
}

# Feature flags
FEATURES = {
    "symptom_assessment": True,
    "ai_recommendations": True,
    "assessment_history": True,
    "superwise_integration": True,
}

# UI settings
UI_CONFIG = {
    "theme": "light",
    "primary_color": "#3b82f6",
    "secondary_color": "#10b981",
    "accent_color": "#f59e0b",
    "ai_color": "#8b5cf6",
    "emergency_color": "#dc2626",
    "max_width": 1200,
}

# Sample data settings
SAMPLE_DATA = {
    "max_assessments": 50,
    "refresh_interval": 300,  # seconds
}
