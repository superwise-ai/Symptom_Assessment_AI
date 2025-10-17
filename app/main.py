"""
Main SympAI Application

This is the main entry point for the SympAI Streamlit application.
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import components
from components.header import create_header
from components.sidebar import create_sidebar
from components.chat_interface import create_chat_interface
from components.assessment_history import create_assessment_history
from components.landing_page import create_landing_page

# Import utilities
from utils.logger import get_logger
from utils.superwise_client import call_superwise_api
from utils.assessment_utils import (
    calculate_assessment_stats,
    update_assessment_stats,
    get_assessment_stats,
    get_assessment_count,
)


# Page navigation helper functions
def set_page(page_name: str):
    """Set the current page in session state"""
    if st.session_state.current_page != page_name:
        st.session_state.current_page = page_name
        logger = get_logger(__name__)
        logger.info(f"🔄 Page set to: {page_name}")
        st.rerun()


def get_current_page() -> str:
    """Get the current page from session state"""
    return st.session_state.get("current_page", "landing")


def navigate_to_page(page_name: str):
    """Navigate to a specific page"""
    set_page(page_name)


# Page configuration
st.set_page_config(
    page_title="SympAI",
    page_icon="app/assets/superwise_icon.svg",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
<style>
    /* Global styles */
    .main .block-container {
        padding-top: 0rem;
        padding-bottom: 2rem;
    }
    
    /* Remove any top margin from the first element */
    .main .block-container > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* Ensure header starts from top */
    .stApp > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* Remove main content area spacing */
    .main .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    
    /* Ensure no gaps between sidebar and main content */
    .stApp > div {
        gap: 0 !important;
    }
    
    /* Remove any margin between sidebar and main */
    .stApp .main .block-container {
        margin-left: 0 !important;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #c1c1c1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #a8a8a8;
    }
    
    /* Ensure proper text colors */
    .stMarkdown, .stMarkdown * {
        color: #31333f !important;
    }
    
    .stHeader, .stHeader * {
        color: #31333f !important;
    }
    
    .stSubheader, .stSubheader * {
        color: #31333f !important;
    }
    
    /* Main content text colors */
    .main div, .main div * {
        color: #31333f !important;
    }
    
    /* AI Assessment styling */
    .ai-assessment {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    
    .emergency-alert {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
</style>
""",
    unsafe_allow_html=True,
)


def main():
    """
    Main application function that orchestrates all components.
    """

    # Get logger for main application
    logger = get_logger(__name__)
    logger.info("🎯 SympAI main application started")

    # Initialize page state
    if "current_page" not in st.session_state:
        st.session_state.current_page = "landing"
        logger.info("🔧 Initialized session state: current_page = landing")

    # Initialize assessment history
    if "assessment_history" not in st.session_state:
        st.session_state.assessment_history = []
        logger.info("🔧 Initialized assessment history")

    # Initialize assessment statistics
    if "assessment_stats" not in st.session_state:
        st.session_state.assessment_stats = {
            "total_assessments": 0,
            "urgent_count": 0,
            "routine_count": 0,
            "general_count": 0,
            "last_assessment_time": None,
        }
        logger.info("🔧 Initialized assessment statistics")

    # Show landing page if not on main app
    if st.session_state.current_page == "landing":
        create_landing_page()
        return

    # User is on main application - show header and sidebar
    create_header(show_tagline=True)
    create_sidebar()

    # Main content area based on session state
    current_page = st.session_state.current_page
    if current_page == "assessment" or current_page is None:
        show_assessment()
    elif current_page == "history":
        show_history()


def show_assessment():
    """
    Displays the main symptom assessment page.
    """
    st.markdown("## 🤖 AI-Powered Symptom Assessment")
    st.markdown(
        "Describe your symptoms and get intelligent recommendations from our Superwise AI agent."
    )

    # Create symptom input interface
    create_chat_interface()


def show_history():
    """
    Displays the assessment history page.
    """
    create_assessment_history()


if __name__ == "__main__":
    main()
