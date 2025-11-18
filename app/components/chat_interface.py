"""
Chat interface component for SympAI

This module creates the conversational symptom input interface.
"""

import streamlit as st
from datetime import datetime
from utils.superwise_client import validate_symptoms_input
from utils.logger import get_logger
from components.api_client import get_ai_assessment
from utils.assessment_utils import update_assessment_stats
from utils.assessment_utils import categorize_assessment
from utils.assessment_utils import is_valid_medical_response
from utils.assessment_utils import parse_ai_response
from utils.css_styles import get_assessment_background_styles, get_disclaimer_dialog_styles
from utils.assessment_enums import AssessmentCategory


def on_dismiss_callback():
    """Callback when dialog is dismissed without accepting"""
    if not st.session_state.get("disclaimer_accepted", False):
        st.session_state.disclaimer_accepted = False


@st.dialog(
    "⚠️ Important Disclaimer",
    width="large",
    dismissible=True,
    on_dismiss=on_dismiss_callback,
)
def show_disclaimer_dialog():
    """
    Display disclaimer dialog using Streamlit's st.dialog decorator.
    The dialog appears as a modal overlay that blocks interaction.
    """
    # Load disclaimer dialog styles
    st.markdown(get_disclaimer_dialog_styles(), unsafe_allow_html=True)

    st.markdown("### Medical Disclaimer")

    disclaimer_text = """
    I understand this tool is strictly for use case demonstration purposes and this tool does not provide medical advice. 
    It is intended for informational and promotional purposes only. This tool may leverage certain generative artificial 
    intelligence tools to generate results, and is not a substitute for professional medical advice, diagnosis or treatment. 
    Never ignore professional medical advice in seeking treatment because of something you have read on the SUPERWISE® Site 
    or any SUPERWISE® demo materials. If you think you may have a medical emergency, immediately call your doctor or dial 911.
    """

    st.markdown(disclaimer_text)
    st.markdown("---")

    # Checkbox for user acknowledgment
    i_understand = st.checkbox("I understand", key="disclaimer_checkbox")

    # Buttons
    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("Cancel", use_container_width=True, type="secondary"):
            st.session_state.disclaimer_accepted = False
            st.session_state.dialog_closed = True
            st.rerun()

    with col2:
        proceed_disabled = not i_understand
        if st.button(
            "Proceed",
            use_container_width=True,
            type="primary",
            disabled=proceed_disabled,
        ):
            st.session_state.disclaimer_accepted = True
            st.session_state.dialog_closed = True
            st.rerun()


def create_chat_interface():
    """
    Create the conversational symptom input interface.
    """
    logger = get_logger(__name__)

    st.markdown("### 💬 Describe Your Symptoms")
    st.markdown(
        "Please describe your symptoms in detail. The more information you provide, the better our AI can assist you."
    )

    # Patient context section - simple form
    st.markdown("#### 📋 Patient Information (Optional)")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input(
            "Age", min_value=0, max_value=120, value=None, help="Your age (optional)"
        )
        gender = st.selectbox(
            "Gender",
            ["Not specified", "Male", "Female", "Other"],
            help="Your gender (optional)",
        )

    with col2:
        medical_history = st.text_area(
            "Medical History",
            placeholder="Any relevant medical conditions, medications, or allergies (optional)",
            help="Any relevant medical history that might help with assessment",
        )

    # Main symptom input
    st.markdown("#### 🩺 Symptom Description")

    symptoms_text = st.text_area(
        "Please describe your symptoms in detail:",
        placeholder="""Example: I've been experiencing chest pain for the past 2 hours. 
        It's a sharp, stabbing pain that gets worse when I breathe deeply or move. 
        I also feel short of breath and have been sweating. The pain started suddenly 
        while I was resting. I have a history of high blood pressure.""",
        height=200,
        help="Be as detailed as possible about your symptoms, when they started, severity, and any triggers.",
    )

    # Character count
    char_count = len(symptoms_text) if symptoms_text else 0
    st.caption(f"Characters: {char_count}/2000")

    # Initialize disclaimer state if not exists
    if "disclaimer_accepted" not in st.session_state:
        st.session_state.disclaimer_accepted = False
    if "dialog_closed" not in st.session_state:
        st.session_state.dialog_closed = False

    # Assessment button
    if st.button("🤖 Get AI Assessment", type="primary", use_container_width=True):
        # Reset flags and show disclaimer dialog
        st.session_state.dialog_closed = False
        st.session_state.disclaimer_accepted = False
        show_disclaimer_dialog()

    # Check if dialog was closed and user accepted the disclaimer
    # Only proceed if dialog is closed AND user accepted
    if (
        st.session_state.get("dialog_closed", False)
        and st.session_state.get("disclaimer_accepted", False)
    ):
        # Reset flags for next time
        st.session_state.dialog_closed = False
        st.session_state.disclaimer_accepted = False

        # Validate input
        is_valid, error_msg = validate_symptoms_input(symptoms_text)

        if not is_valid:
            st.error(f"❌ {error_msg}")
            return

        # Prepare patient context
        patient_context = {}
        if age is not None:
            patient_context["age"] = age
        if gender != "Not specified":
            patient_context["gender"] = gender
        if medical_history.strip():
            patient_context["medical_history"] = medical_history.strip()

        # Prepare patient data for API call
        patient_data = {
            "age": age,
            "gender": gender if gender != "Not specified" else None,
            "medical_history": medical_history.strip() if medical_history else "",
            "symptoms_description": symptoms_text.strip(),
            "timestamp": datetime.now().isoformat(),
        }

        # Show loading and call API
        with st.spinner("🤖 AI is analyzing your symptoms..."):
            logger.info("🔄 Starting symptom assessment")

            # Call new API client
            assessment_result = get_ai_assessment(patient_data)

            logger.info(f"Assessment result: {assessment_result}")

            if assessment_result["success"]:
                # Store result and display it directly
                st.session_state.current_assessment = assessment_result["data"]

                # Check for guardrails violations
                metadata = assessment_result["data"].get("metadata", {})
                is_guardrails_violated = metadata.get("is_guardrails_violated", False)
                ai_output = assessment_result["data"].get("output", "")

                logger.info(f"Is guardrails violated: {is_guardrails_violated}")

                # Validate if this is a valid medical response
                is_valid_response = is_valid_medical_response(ai_output)

                if not is_valid_response:
                    # This is a timeout/error response - don't add to history or update stats
                    st.warning("⚠️ API Processing Warning")
                    st.markdown(
                        """
                    <div class="api-warning">
                        <h4>⚠️ Processing Timeout</h4>
                        <p>The AI assessment took longer than expected to process. This may be due to:</p>
                        <ul>
                            <li>Complex symptom description requiring more analysis time</li>
                            <li>High server load</li>
                            <li>Detailed medical reasoning requirements</li>
                        </ul>
                        <p><strong>Recommendation:</strong> Please try again with a more concise symptom description, or consult with a healthcare provider directly.</p>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )
                    logger.warning(
                        "⚠️ Assessment not added to history due to timeout/error response"
                    )

                    # Display the raw response for debugging
                    if ai_output:
                        st.markdown("**Raw API Response:**")
                        st.code(ai_output, language="text")

                else:
                    # Valid medical response - add to history and update stats
                    history_entry = {
                        "timestamp": datetime.now().isoformat(),
                        "symptoms": symptoms_text.strip(),
                        "patient_context": patient_context,
                        "assessment": assessment_result["data"],
                        "ai_output": ai_output,
                        "metadata": metadata,
                        "is_guardrails_violated": is_guardrails_violated,
                    }
                    st.session_state.assessment_history.append(history_entry)

                    # Update assessment statistics
                    update_assessment_stats(history_entry)

                    # Display appropriate message based on guardrails status
                    if is_guardrails_violated:
                        st.warning("⚠️ Assessment completed with content restrictions")
                        logger.warning(
                            "⚠️ Assessment completed with guardrails violations"
                        )
                    else:
                        st.success("✅ Assessment completed!")
                        logger.info("✅ Assessment completed successfully")

                # Only display assessment results for valid responses
                if is_valid_response:
                    # Display results directly
                    st.markdown("---")
                    st.markdown("## 🤖 AI Assessment Results")

                    # Load assessment background styles
                    st.markdown(
                        get_assessment_background_styles(), unsafe_allow_html=True
                    )

                    # Handle guardrails violations and normal assessments
                    if is_guardrails_violated:
                        # Guardrails violated - show warning styling and message
                        css_class = "assessment-warning"
                        type_class = "assessment-type-warning"
                        type_text = "⚠️ CONTENT RESTRICTED"

                        # Display assessment type indicator
                        st.markdown(
                            f'<div class="{type_class}">{type_text}</div>',
                            unsafe_allow_html=True,
                        )

                        # Display warning header and message
                        st.markdown("### ⚠️ Restricted Content Notice")
                        st.warning(
                            """
                        **Content Restriction Applied**
                        
                        Your input has triggered content safety measures. The AI response has been modified or restricted to ensure appropriate medical guidance.
                        """
                        )
                    else:
                        # Normal assessment - categorize and show medical assessment
                        assessment_category = categorize_assessment(ai_output)

                        if assessment_category == AssessmentCategory.URGENT_EMERGENCY:
                            css_class = "assessment-urgent"
                            type_class = "assessment-type-urgent"
                            type_text = "🚨 URGENT/EMERGENCY"
                        elif assessment_category == AssessmentCategory.ROUTINE:
                            css_class = "assessment-routine"
                            type_class = "assessment-type-routine"
                            type_text = "✅ ROUTINE"
                        else:
                            css_class = "assessment-general"
                            type_class = "assessment-type-general"
                            type_text = "ℹ️ GENERAL"

                        # Display assessment type indicator
                        st.markdown(
                            f'<div class="{type_class}">{type_text}</div>',
                            unsafe_allow_html=True,
                        )

                        # Display normal assessment header
                        st.markdown("### 📋 Assessment Summary")

                    # Parse AI response into structured sections
                    parsed_sections = parse_ai_response(ai_output)

                    # Check if we have any structured sections
                    has_structured_sections = any(parsed_sections.values())

                    if has_structured_sections:
                        # Display structured sections ONLY if they exist in the AI output
                        if parsed_sections["reasoning"]:
                            st.markdown("### 🧠 Medical Reasoning")
                            st.markdown(
                                f'<div class="{css_class}">{parsed_sections["reasoning"]}</div>',
                                unsafe_allow_html=True,
                            )

                        if parsed_sections["guidance"]:
                            st.markdown("### 💡 Recommended Actions")
                            st.markdown(
                                f'<div class="{css_class}">{parsed_sections["guidance"]}</div>',
                                unsafe_allow_html=True,
                            )

                        if parsed_sections["disclaimer"]:
                            st.markdown("### ⚠️ Important Notice")
                            st.markdown(
                                f"""
                            <div style="background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%); border: 1px solid #ffc107; border-left: 4px solid #ff9800; padding: 1rem; border-radius: 8px; margin: 1rem 0; box-shadow: 0 2px 8px rgba(255, 152, 0, 0.1);">
                                {parsed_sections["disclaimer"]}
                            </div>
                            """,
                                unsafe_allow_html=True,
                            )
                    else:
                        # Fallback to original display if no structured sections found
                        st.markdown(
                            f'<div class="{css_class}">{ai_output}</div>',
                            unsafe_allow_html=True,
                        )

                    # Add a note about the assessment
                    st.markdown("---")
                    if is_guardrails_violated:
                        st.error(
                            """
                        **Important Note:** This assessment was restricted due to content safety measures. 
                        Please rephrase your symptoms and try again, or consult with a qualified healthcare provider directly.
                        """
                        )
                    else:
                        st.error(
                            """
                        **Important Note:** This AI assessment is for informational purposes only and should not replace professional medical advice. 
                        Always consult with a qualified healthcare provider for proper diagnosis and treatment.
                        """
                        )

            else:
                # API call failed - don't add to history, don't update stats
                st.error("❌ Assessment failed")
                logger.error(
                    f"Assessment failed: {assessment_result.get('error', 'Unknown error')}"
                )

                # Show error details if available
                if "details" in assessment_result:
                    st.error(f"Details: {assessment_result['details']}")

                # Don't add to assessment_history or update stats for failed API calls

    # Help section - moved outside button block to avoid spinner interference
    st.markdown("---")
    st.markdown("### 💡 Tips for Better Assessment")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
        **✅ Include:**
        - When symptoms started
        - Severity (mild, moderate, severe)
        - What makes it better/worse
        - Associated symptoms
        - Duration and frequency
        """
        )

    with col2:
        st.markdown(
            """
        **❌ Avoid:**
        - Self-diagnosis
        - Medication requests
        - Emergency situations (call 911)
        - Vague descriptions
        - Multiple unrelated symptoms
        """
        )

    # Disclaimer notice
    st.markdown("---")
    st.warning(
        """
    **Important Disclaimer**: This use case is intended solely for demonstration purposes and does not provide medical advice. 
    It is designed for informational and promotional use only. The tool may leverage generative artificial intelligence to produce 
    outputs and is not a substitute for professional medical advice, diagnosis, or treatment. Never disregard or delay seeking 
    professional medical advice because of information provided through the SUPERWISE® site or any SUPERWISE® demo materials. 
    If you believe you may be experiencing a medical emergency, immediately contact your doctor or call 911.
    """
    )
