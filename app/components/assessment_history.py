"""
Assessment history component for SympAI

This module displays previous assessment results and history.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
from collections import defaultdict
import plotly.express as px
import plotly.graph_objects as go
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
    sorted_history = sorted(
        assessment_history, key=lambda x: x["timestamp"], reverse=True
    )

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
        st.markdown(
            f"""
        <div>
            <div class="metric-label">Total Assessments</div>
            <div class="metric-value-large">{len(history)}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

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
                assessment_types[category_str] = (
                    assessment_types.get(category_str, 0) + 1
                )

        most_common = (
            max(assessment_types.items(), key=lambda x: x[1])
            if assessment_types
            else ("None", 0)
        )
        most_common_display = (
            most_common[0][:12] + "..." if len(most_common[0]) > 12 else most_common[0]
        )

        st.markdown(
            f"""
        <div>
            <div class="metric-label">Most Common Type</div>
            <div class="metric-value-small">{most_common_display}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        # Average assessment length (as a proxy for complexity)
        output_lengths = [len(a.get("ai_output", "")) for a in history]
        avg_length = sum(output_lengths) / len(output_lengths) if output_lengths else 0

        st.markdown(
            f"""
        <div>
            <div class="metric-label">Avg Response Length</div>
            <div class="metric-value">{avg_length:.0f} chars</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col4:
        # Recent assessment date
        if history:
            recent_date = datetime.fromisoformat(history[0]["timestamp"]).strftime(
                "%m/%d"
            )
            st.markdown(
                f"""
            <div>
                <div class="metric-label">Last Assessment</div>
                <div class="metric-value">{recent_date}</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
            <div>
                <div class="metric-label">Last Assessment</div>
                <div class="metric-value">N/A</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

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

        table_data.append(
            {
                "Date": timestamp.strftime("%m/%d/%Y"),
                "Time": timestamp.strftime("%H:%M"),
                "Symptoms": (
                    assessment["symptoms"][:50] + "..."
                    if len(assessment["symptoms"]) > 50
                    else assessment["symptoms"]
                ),
                "Type": assessment_type,
                "Response Length": f"{len(ai_output)} chars",
            }
        )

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
        with st.expander(
            f"Assessment #{len(history) - i} - {datetime.fromisoformat(assessment['timestamp']).strftime('%B %d, %Y at %H:%M')}",
            expanded=(i == 0),
        ):

            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("**Symptoms Described:**")
                st.markdown(f"*{assessment['symptoms']}*")

                # AI Assessment details
                ai_output = assessment.get("ai_output", "")
                if ai_output:
                    st.markdown("**AI Assessment:**")
                    st.markdown(ai_output)

            with col2:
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
        # Create pie chart for assessment type distribution
        labels = list(assessment_types.keys())
        values = list(assessment_types.values())

        # First row: Pie Chart and Bar Chart
        col1, col2 = st.columns(2)

        with col1:
            # Pie Chart
            fig_pie = px.pie(
                values=values,
                names=labels,
                title="Assessment Type Distribution",
                color_discrete_sequence=[
                    "#667eea",
                    "#764ba2",
                    "#f093fb",
                    "#f5576c",
                    "#4facfe",
                ],
            )
            fig_pie.update_traces(
                textposition="inside",
                textinfo="percent+label",
                hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>",
            )
            fig_pie.update_layout(
                height=400, showlegend=True, font=dict(size=12), title_font_size=16
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            # Bar Chart for better comparison
            fig_bar = px.bar(
                x=labels,
                y=values,
                title="Assessment Type Count",
                labels={"x": "Assessment Type", "y": "Count"},
                color=values,
                color_continuous_scale="viridis",
            )
            fig_bar.update_layout(
                height=400, xaxis_tickangle=-45, font=dict(size=12), title_font_size=16
            )
            fig_bar.update_traces(
                hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>"
            )
            st.plotly_chart(fig_bar, use_container_width=True)

    # Assessment frequency
    st.markdown("**Assessment Frequency:**")

    # Group by date
    daily_counts = defaultdict(int)

    for assessment in history:
        date = datetime.fromisoformat(assessment["timestamp"]).strftime("%Y-%m-%d")
        daily_counts[date] += 1

    if daily_counts:
        # Prepare data for charts
        dates = sorted(daily_counts.keys())
        counts = [daily_counts[date] for date in dates]

        # Second row: Line Chart and Bar Chart
        col3, col4 = st.columns(2)

        with col3:
            # Line Chart for trend visualization
            fig_line = go.Figure()
            fig_line.add_trace(
                go.Scatter(
                    x=dates,
                    y=counts,
                    mode="lines+markers",
                    name="Daily Assessments",
                    line=dict(color="#667eea", width=3),
                    marker=dict(size=8, color="#667eea"),
                    hovertemplate="<b>%{x}</b><br>Assessments: %{y}<extra></extra>",
                )
            )

            fig_line.update_layout(
                title="Assessment Frequency Over Time",
                xaxis_title="Date",
                yaxis_title="Number of Assessments",
                height=400,
                xaxis=dict(tickformat="%Y-%m-%d", tickangle=45),
                font=dict(size=12),
                title_font_size=16,
            )
            st.plotly_chart(fig_line, use_container_width=True)

        with col4:
            # Bar Chart for daily counts
            fig_daily_bar = px.bar(
                x=dates,
                y=counts,
                title="Daily Assessment Count",
                labels={"x": "Date", "y": "Number of Assessments"},
                color=counts,
                color_continuous_scale="blues",
            )
            fig_daily_bar.update_layout(
                height=400, xaxis_tickangle=45, font=dict(size=12), title_font_size=16
            )
            fig_daily_bar.update_traces(
                hovertemplate="<b>%{x}</b><br>Assessments: %{y}<extra></extra>"
            )
            st.plotly_chart(fig_daily_bar, use_container_width=True)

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

            export_data.append(
                {
                    "Date": datetime.fromisoformat(assessment["timestamp"]).strftime(
                        "%Y-%m-%d"
                    ),
                    "Time": datetime.fromisoformat(assessment["timestamp"]).strftime(
                        "%H:%M:%S"
                    ),
                    "Symptoms": assessment["symptoms"],
                    "Assessment_Type": assessment_type,
                    "Response_Length": len(ai_output),
                    "AI_Output": ai_output,
                }
            )

        df = pd.DataFrame(export_data)
        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"sympai_assessment_history_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
        )
