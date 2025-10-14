"""
Sidebar component for SympAI

This module creates the navigation sidebar.
"""

import streamlit as st
import base64
from datetime import datetime
from utils.logger import get_logger
from utils.assessment_utils import get_assessment_stats
from utils.assessment_enums import AssessmentStats


def create_sidebar():
    """
    Create the navigation sidebar.
    
    Returns:
        str: Selected page name
    """
    logger = get_logger(__name__)
    
    # Read and encode logo as base64
    with open("app/assets/superwise_logo.svg", "rb") as f:
        data = f.read()
        encoded = base64.b64encode(data).decode()
    
    with st.sidebar:
        # Logo section
        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 1rem;">
            <img src="data:image/svg+xml;base64,{encoded}" alt="SUPERWISE Logo" style="height: 40px; width: auto;">
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Navigation buttons
        current_page = st.session_state.get("current_page", "assessment")
        
        # Assessment button - only trigger if not already on assessment page
        if st.button("🏠 Assessment", use_container_width=True):
            if current_page != "assessment":
                logger.info("🏠 Navigation: Assessment page")
                st.session_state.current_page = "assessment"
                st.rerun()
        
        # History button - only trigger if not already on history page
        if st.button("📋 History", use_container_width=True):
            if current_page != "history":
                logger.info("📋 Navigation: History page")
                st.session_state.current_page = "history"
                st.rerun()
        
        
        st.markdown("---")
        
        # Session info
        st.markdown("### 📊 Session Info")
        
        # Get assessment statistics using consolidated function
        stats = get_assessment_stats()
        
        # Display metrics
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Assessments", stats[AssessmentStats.TOTAL_ASSESSMENTS])
        
        with col2:
            st.metric("Urgent/Emergency", stats[AssessmentStats.URGENT_COUNT])
        
        # Additional metrics if there are assessments
        if stats[AssessmentStats.TOTAL_ASSESSMENTS] > 0:
            st.markdown("**Assessment Types:**")
            st.markdown(f"• Urgent/Emergency: {stats[AssessmentStats.URGENT_COUNT]}")
            st.markdown(f"• Routine: {stats[AssessmentStats.ROUTINE_COUNT]}")
            st.markdown(f"• General: {stats[AssessmentStats.GENERAL_COUNT]}")
            
            # Show last assessment time
            if stats[AssessmentStats.LAST_ASSESSMENT_TIME]:
                last_time = datetime.fromisoformat(stats[AssessmentStats.LAST_ASSESSMENT_TIME])
                st.markdown(f"**Last Assessment:** {last_time.strftime('%H:%M')}")
        
        # Current page
        st.info(f"Current: {current_page.title()}")
        
        st.markdown("---")
        
        # Emergency contact
        st.markdown("### 🚨 Emergency")
        st.markdown("""
        **If you're experiencing a medical emergency, call 911 immediately.**
        
        SympAI is not a substitute for emergency medical care.
        """)
        
        # Return current page (no change)
        return current_page
