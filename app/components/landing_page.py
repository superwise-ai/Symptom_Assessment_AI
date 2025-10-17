"""
Landing Page Component for SympAI

This component creates the landing page shown when user is not logged in.
"""

import streamlit as st
import base64

# Import global logging
from utils.logger import get_logger
from utils.css_styles import get_common_styles, get_component_specific_styles
from components.header import create_header

# Read and encode doctor banner image as base64
with open("app/assets/image_doctor_banner.avif", "rb") as f:
    doctor_data = f.read()
    doctor_encoded = base64.b64encode(doctor_data).decode()


def create_landing_page():
    """
    Creates the landing page component with header and dashboard redirect.

    Returns:
        None: Renders the landing page directly to the Streamlit app
    """
    # Get logger for landing page
    logger = get_logger(__name__)
    logger.info("🚀 Creating SympAI landing page component")

    # Load common CSS styles and component-specific styles
    st.markdown(get_common_styles(), unsafe_allow_html=True)
    st.markdown(get_component_specific_styles("header"), unsafe_allow_html=True)
    st.markdown(get_component_specific_styles("landing_page"), unsafe_allow_html=True)

    # Create header using the reusable component
    create_header(show_tagline=True)

    # Image Banner with Doctor Photo and Overlay Text
    st.markdown(
        f"""
    <div class="image-banner" style="background-image: linear-gradient(135deg, rgba(255, 77, 77, 0.8) 0%, rgba(255, 0, 0, 25%) 50%, rgba(204, 0, 0, 25%) 100%), url('data:image/avif;base64,{doctor_encoded}'); background-size: cover; background-position: center; background-repeat: no-repeat;">
        <div class="banner-content">
            <div class="banner-text">
                <h1 class="banner-title">AI-Powered Symptom Assessment</h1>
                <p class="banner-subtitle">
                    Get instant, intelligent symptom evaluation powered by advanced AI technology. 
                    Our system provides accurate triage recommendations and guides you to the right level of care.
                </p>
                <div class="banner-features">
                    <div class="banner-feature">
                        <span class="feature-icon">⚡</span>
                        <span>Instant Results</span>
                    </div>
                    <div class="banner-feature">
                        <span class="feature-icon">🛡️</span>
                        <span>Clinically Validated</span>
                    </div>
                    <div class="banner-feature">
                        <span class="feature-icon">🎯</span>
                        <span>Accurate Triage</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Landing page content using Streamlit components
    st.markdown(
        """
    <div class="landing-content">
        <h1 class="welcome-title">Need Symptom Assessment?</h1>
        <p class="welcome-subtitle">
            Describe your symptoms to our AI assistant and receive 
            personalized guidance on the next steps for your care.
        </p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Use Streamlit button for dashboard redirect
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button(
            "🤖 Ask AI for Symptom Assessment",
            key="symptom_assessment_btn",
            use_container_width=True,
        ):
            logger.info(
                "🤖 Symptom assessment button clicked - redirecting to assessment"
            )
            st.session_state.current_page = "assessment"
            st.rerun()

    # Healthcare Services Section
    st.markdown(
        """
    <div class="healthcare-services-section">
        <div class="services-container">
            <div class="service-section emergency-card">
                <div class="service-icon emergency-icon">🔔</div>
                <div class="service-category emergency-category">URGENT/EMERGENCY</div>
                <h3 class="service-title">Emergency Triage</h3>
                <p class="service-description">Identify symptoms that need immediate attention</p>
            </div>
            <div class="service-section routine-card">
                <div class="service-icon routine-icon">📅</div>
                <div class="service-category routine-category">ROUTINE</div>
                <h3 class="service-title">Routine Care</h3>
                <p class="service-description">Schedule appropriate follow-up with your provider</p>
            </div>
            <div class="service-section wellness-card">
                <div class="service-icon wellness-icon">💙</div>
                <div class="service-category wellness-category">GENERAL</div>
                <h3 class="service-title">General Wellness</h3>
                <p class="service-description">Get evidence based recommendations for general health</p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Medical Team and Trust Section
    st.markdown(
        """
    <div class="bottom-section">
        <div class="medical-team-section">
            <div class="medical-team-title">MEDICAL TEAM</div>
            <div class="medical-team-content">
                <div>Healthcare</div>
                <div>Professionals</div>
                <div>Working Together</div>
            </div>
        </div>
        <div class="trust-section">
            <div class="trust-title">Trusted Healthcare Technology</div>
            <div class="trust-features">
                <div class="trust-item"> HIPAA Compliant</div>
                <div class="trust-item"> Clinician Reviewed</div>
                <div class="trust-item"> Continuous Monitoring</div>
                <div class="trust-item"> Evidence-Based</div>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    logger.info("✅ SympAI landing page rendering completed")
