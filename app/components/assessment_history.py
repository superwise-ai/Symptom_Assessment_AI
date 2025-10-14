"""
Assessment history component for SympAI

This module displays previous assessment results and history.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
from collections import defaultdict
from utils.logger import get_logger
from utils.assessment_utils import categorize_assessment
from utils.assessment_enums import AssessmentCategory
from utils.css_styles import get_assessment_background_styles



def create_assessment_history():
    """
    Create the assessment history display.
    """
    logger = get_logger(__name__)
    
    # Check if there's any history
    assessment_history = st.session_state.get("assessment_history", [])
    
    if not assessment_history:
        st.info("📋 No assessment history available yet.")
        st.markdown("Complete your first symptom assessment to see your history here.")
        
        if st.button("🤖 Start First Assessment"):
            st.session_state.current_page = "assessment"
            st.rerun()
        return
    
    st.markdown(f"### 📋 Assessment History ({len(assessment_history)} assessments)")
    
    # Sort by timestamp (most recent first)
    sorted_history = sorted(assessment_history, key=lambda x: x["timestamp"], reverse=True)
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["📊 Summary", "📋 Detailed View", "📈 Analytics"])
    
    with tab1:
        create_history_summary(sorted_history)
    
    with tab2:
        create_detailed_history(sorted_history)
    
    with tab3:
        create_history_analytics(sorted_history)


def create_history_summary(history):
    """
    Create a summary view of assessment history.
    """
    # Load CSS styles for metrics
    st.markdown(get_assessment_background_styles(), unsafe_allow_html=True)
    
    st.markdown("#### 📊 Quick Overview")
    
    # Summary metrics with custom font sizes
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div>
            <div class="metric-label">Total Assessments</div>
            <div class="metric-value-large">{len(history)}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Count assessments by type using keyword-based categorization
        assessment_types = {}
        for assessment in history:
            # Check if this assessment has guardrails violations
            is_guardrails_violated = assessment.get("is_guardrails_violated", False)
            
            if not is_guardrails_violated:
                ai_output = assessment.get("ai_output", "")
                category = categorize_assessment(ai_output)
                category_str = str(category)  # Convert enum to string
                assessment_types[category_str] = assessment_types.get(category_str, 0) + 1
        
        most_common = max(assessment_types.items(), key=lambda x: x[1]) if assessment_types else ("None", 0)
        most_common_display = most_common[0][:12] + "..." if len(most_common[0]) > 12 else most_common[0]
        
        st.markdown(f"""
        <div>
            <div class="metric-label">Most Common Type</div>
            <div class="metric-value-small">{most_common_display}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        # Average assessment length (as a proxy for complexity)
        output_lengths = [len(a.get("ai_output", "")) for a in history]
        avg_length = sum(output_lengths) / len(output_lengths) if output_lengths else 0
        
        st.markdown(f"""
        <div>
            <div class="metric-label">Avg Response Length</div>
            <div class="metric-value">{avg_length:.0f} chars</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        # Recent assessment date
        if history:
            recent_date = datetime.fromisoformat(history[0]["timestamp"]).strftime("%m/%d")
            st.markdown(f"""
            <div>
                <div class="metric-label">Last Assessment</div>
                <div class="metric-value">{recent_date}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div>
                <div class="metric-label">Last Assessment</div>
                <div class="metric-value">N/A</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Recent assessments table
    st.markdown("#### 📋 Recent Assessments")
    
    # Prepare data for table
    table_data = []
    for i, assessment in enumerate(history[:5]):  # Show last 5
        timestamp = datetime.fromisoformat(assessment["timestamp"])
        ai_output = assessment.get("ai_output", "")
        
        # Determine assessment type using keyword-based categorization
        is_guardrails_violated = assessment.get("is_guardrails_violated", False)
        if is_guardrails_violated:
            assessment_type = "Guardrails Violated"
        else:
            category = categorize_assessment(ai_output)
            assessment_type = str(category)  # Convert enum to string
        
        table_data.append({
            "Date": timestamp.strftime("%m/%d/%Y"),
            "Time": timestamp.strftime("%H:%M"),
            "Symptoms": assessment["symptoms"][:50] + "..." if len(assessment["symptoms"]) > 50 else assessment["symptoms"],
            "Type": assessment_type,
            "Response Length": f"{len(ai_output)} chars"
        })
    
    if table_data:
        df = pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No assessment data available for table view.")


def create_detailed_history(history):
    """
    Create detailed view of assessment history.
    """
    st.markdown("#### 📋 Detailed Assessment History")
    
    for i, assessment in enumerate(history):
        with st.expander(f"Assessment #{len(history) - i} - {datetime.fromisoformat(assessment['timestamp']).strftime('%B %d, %Y at %H:%M')}", expanded=(i == 0)):
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown("**Symptoms Described:**")
                st.markdown(f"*{assessment['symptoms']}*")
                
                # AI Assessment details
                ai_output = assessment.get("ai_output", "")
                if ai_output:
                    st.markdown("**AI Assessment:**")
                    st.markdown(ai_output)
                    
                    # Determine assessment type using keyword-based categorization
                    is_guardrails_violated = assessment.get("is_guardrails_violated", False)
                    if is_guardrails_violated:
                        st.warning("⚠️ Assessment with Content Restrictions")
                    else:
                        category = categorize_assessment(ai_output)
                        if category == AssessmentCategory.URGENT_EMERGENCY:
                            st.error("🚨 Urgent/Emergency Assessment")
                        elif category == AssessmentCategory.ROUTINE:
                            st.success("✅ Routine Assessment")
                        else:
                            st.info("ℹ️ General Assessment")
            
            with col2:
                # Assessment metrics
                response_length = len(ai_output)
                st.metric("Response Length", f"{response_length} chars")
                
                # Patient context
                patient_context = assessment.get("patient_context", {})
                if patient_context:
                    st.markdown("**Patient Context:**")
                    if "age" in patient_context:
                        st.markdown(f"Age: {patient_context['age']}")
                    if "gender" in patient_context:
                        st.markdown(f"Gender: {patient_context['gender']}")
                
            
            st.markdown("---")


def create_history_analytics(history):
    """
    Create analytics view of assessment history.
    """
    st.markdown("#### 📈 Assessment Analytics")
    
    if len(history) < 2:
        st.info("Complete more assessments to see analytics and trends.")
        return
    
    # Assessment type distribution
    st.markdown("**Assessment Type Distribution:**")
    assessment_types = {}
    for assessment in history:
        is_guardrails_violated = assessment.get("is_guardrails_violated", False)
        if is_guardrails_violated:
            assessment_type = "Guardrails Violated"
        else:
            ai_output = assessment.get("ai_output", "")
            category = categorize_assessment(ai_output)
            assessment_type = str(category)  # Convert enum to string
        assessment_types[assessment_type] = assessment_types.get(assessment_type, 0) + 1
    
    if assessment_types:
        # Create a simple bar chart using columns
        max_count = max(assessment_types.values())
        
        for assessment_type, count in assessment_types.items():
            percentage = (count / len(history)) * 100
            st.markdown(f"**{assessment_type}**: {count} assessments ({percentage:.1f}%)")
            
            # Visual bar
            bar_width = int((count / max_count) * 50)
            st.markdown(f"`{'█' * bar_width}{'░' * (50 - bar_width)}`")
    
    # Response length trends
    st.markdown("**AI Response Length Trends:**")
    response_lengths = [len(a.get("ai_output", "")) for a in history]
    
    if response_lengths:
        avg_length = sum(response_lengths) / len(response_lengths)
        min_length = min(response_lengths)
        max_length = max(response_lengths)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Average Length", f"{avg_length:.0f} chars")
        
        with col2:
            st.metric("Longest Response", f"{max_length} chars")
        
        with col3:
            st.metric("Shortest Response", f"{min_length} chars")
    
    # Assessment frequency
    st.markdown("**Assessment Frequency:**")
    
    # Group by date
    daily_counts = defaultdict(int)
    
    for assessment in history:
        date = datetime.fromisoformat(assessment["timestamp"]).strftime("%Y-%m-%d")
        daily_counts[date] += 1
    
    if daily_counts:
        st.markdown("Assessments per day:")
        for date, count in sorted(daily_counts.items(), reverse=True)[:7]:  # Last 7 days
            formatted_date = datetime.strptime(date, "%Y-%m-%d").strftime("%B %d")
            st.markdown(f"• {formatted_date}: {count} assessment{'s' if count > 1 else ''}")
    
    # Export data option
    st.markdown("---")
    st.markdown("**Export Your Data:**")
    
    if st.button("📊 Export Assessment History"):
        # Create exportable data
        export_data = []
        for assessment in history:
            ai_output = assessment.get("ai_output", "")
            # Determine assessment type using keyword-based categorization
            is_guardrails_violated = assessment.get("is_guardrails_violated", False)
            if is_guardrails_violated:
                assessment_type = "Guardrails Violated"
            else:
                category = categorize_assessment(ai_output)
                assessment_type = str(category)  # Convert enum to string
            
            export_data.append({
                "Date": datetime.fromisoformat(assessment["timestamp"]).strftime("%Y-%m-%d"),
                "Time": datetime.fromisoformat(assessment["timestamp"]).strftime("%H:%M:%S"),
                "Symptoms": assessment["symptoms"],
                "Assessment_Type": assessment_type,
                "Response_Length": len(ai_output),
                "AI_Output": ai_output
            })
        
        df = pd.DataFrame(export_data)
        csv = df.to_csv(index=False)
        
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"sympai_assessment_history_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
