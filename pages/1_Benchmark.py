import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import time

from utils import (
    load_questions,
    get_random_question,
    filter_by_difficulty
)

from evaluator import evaluate_question
from scorer import score_answer
from history import save_result
from report_generator import generate_report

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="AI Benchmark",
    page_icon="🧠",
    layout="wide"
)

# ==========================================================
# Sidebar Branding
# ==========================================================

with st.sidebar:
    st.markdown("""
# 🧠 ReasonBench AI

AI Benchmark Platform

━━━━━━━━━━━━━━
""")

# ==========================================================
# Load CSS
# ==========================================================

try:

    with open("styles.css", encoding="utf-8") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

except FileNotFoundError:
    pass

# ==========================================================
# Header
# ==========================================================

st.title("🧠 AI Benchmark")

st.caption(
    "Evaluate Gemini across Robotics, Coding, Logic, Mathematics and Spatial Intelligence."
)

st.divider()

# ==========================================================
# Benchmark Settings
# ==========================================================

st.subheader("⚙️ Benchmark Settings")

left, right = st.columns(2)

with left:

    category = st.selectbox(
        "📂 Category",
        [
            "Robotics",
            "Coding",
            "Logic",
            "Mathematics",
            "Spatial"
        ]
    )

with right:

    difficulty = st.selectbox(
        "🎯 Difficulty",
        [
            "Easy",
            "Medium",
            "Hard",
            "Expert"
        ]
    )

st.write("")

start = st.button(
    "🚀 Start Benchmark",
    use_container_width=True
)

# ==========================================================
# Run Benchmark
# ==========================================================

if start:

    start_time = time.perf_counter()

    questions = load_questions(category)

    questions = filter_by_difficulty(
        questions,
        difficulty
    )

    if len(questions) == 0:

        st.warning(
            "No questions available for this difficulty."
        )

    else:

        q = get_random_question(
            questions
        )

        st.divider()

        # --------------------------------------------------
        # Benchmark Question
        # --------------------------------------------------

        with st.container(border=True):

            st.subheader(
                "📝 Benchmark Question"
            )

            st.write(
                q["question"]
            )
                    # --------------------------------------------------
        # Gemini Response
        # --------------------------------------------------

        with st.spinner(
            "🤖 Gemini is reasoning..."
        ):

            ai_answer = evaluate_question(
                q["question"]
            )

        with st.container(border=True):

            st.subheader(
                "🤖 Gemini Response"
            )

            st.write(
                ai_answer
            )

        # --------------------------------------------------
        # Reference Solution
        # --------------------------------------------------

        with st.container(border=True):

            st.subheader(
                "✅ Reference Solution"
            )

            st.write(
                q["reference_solution"]
            )

        # --------------------------------------------------
        # Evaluate Response
        # --------------------------------------------------

        with st.spinner(
            "📊 Evaluating AI Response..."
        ):

            report = score_answer(
                q,
                ai_answer
            )

        # --------------------------------------------------
        # Continue only if evaluation succeeded
        # --------------------------------------------------

        if report:

            st.success(
                "✅ Evaluation Complete!"
            )

            # Save benchmark history

            save_result(
                category,
                difficulty,
                report["overall_score"]
            )

            # Generate PDF report

            pdf_path = generate_report(
                q["question"],
                ai_answer,
                q["reference_solution"],
                report
            )

            st.divider()

            st.header(
                "📊 Evaluation Report"
            )

            score = int(
                report.get(
                    "overall_score",
                    0
                )
            )

            # ==========================================================
            # Overall Score Gauge
            # ==========================================================

            gauge = go.Figure(

                go.Indicator(

                    mode="gauge+number",

                    value=score,

                    number={
                        "suffix": "/100",
                        "font": {
                            "size": 40
                        }
                    },

                    title={
                        "text": "🏆 Overall Benchmark Score"
                    },

                    gauge={

                        "axis": {
                            "range": [0, 100]
                        },

                        "bar": {
                            "color": "#4F8BF9"
                        },

                        "steps": [

                            {
                                "range": [0, 40],
                                "color": "#EF4444"
                            },

                            {
                                "range": [40, 70],
                                "color": "#FACC15"
                            },

                            {
                                "range": [70, 100],
                                "color": "#22C55E"
                            }

                        ]
                    }

                )

            )

            gauge.update_layout(
                template="plotly_dark",
                height=400,
                margin=dict(
                    l=20,
                    r=20,
                    t=70,
                    b=20
                )
            )

            st.plotly_chart(
                gauge,
                use_container_width=True
            )
                        # ==========================================================
            # AI Verdict
            # ==========================================================

            if score >= 90:

                verdict = "🏆 EXCELLENT"
                css_class = "excellent"

            elif score >= 80:

                verdict = "✅ GOOD"
                css_class = "good"

            elif score >= 70:

                verdict = "⚠️ FAIR"
                css_class = "fair"

            else:

                verdict = "❌ NEEDS IMPROVEMENT"
                css_class = "poor"

            st.markdown(
                f"""
<div class="verdict {css_class}">
    {verdict}
</div>
""",
                unsafe_allow_html=True
            )

            # ==========================================================
            # Metric Cards
            # ==========================================================

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "🧠 Logic",
                report.get("logical_correctness", 0)
            )

            c2.metric(
                "📚 Completeness",
                report.get("completeness", 0)
            )

            c3.metric(
                "✨ Clarity",
                report.get("clarity", 0)
            )

            c4, c5 = st.columns(2)

            c4.metric(
                "⚡ Efficiency",
                report.get("efficiency", 0)
            )

            c5.metric(
                "🛡 Edge Cases",
                report.get("edge_cases", 0)
            )

            # ==========================================================
            # Radar Chart
            # ==========================================================

            st.divider()

            st.subheader(
                "📡 Reasoning Performance Radar"
            )

            categories = [
                "Logic",
                "Completeness",
                "Clarity",
                "Efficiency",
                "Edge Cases"
            ]

            values = [
                report.get("logical_correctness", 0),
                report.get("completeness", 0),
                report.get("clarity", 0),
                report.get("efficiency", 0),
                report.get("edge_cases", 0)
            ]

            # Close the polygon

            categories.append(categories[0])
            values.append(values[0])

            radar = go.Figure()

            radar.add_trace(

                go.Scatterpolar(

                    r=values,

                    theta=categories,

                    fill="toself",

                    line=dict(
                        color="#4F8BF9",
                        width=3
                    ),

                    fillcolor="rgba(79,139,249,0.35)"

                )

            )

            radar.update_layout(

                template="plotly_dark",

                showlegend=False,

                height=500,

                polar=dict(

                    radialaxis=dict(

                        visible=True,

                        range=[0, 5]

                    )

                )

            )

            st.plotly_chart(
                radar,
                use_container_width=True
            )

            # ==========================================================
            # Hallucination Risk
            # ==========================================================

            risk = report.get(
                "hallucination_risk",
                "Unknown"
            )

            if risk.lower() == "low":
                st.success(f"🟢 Hallucination Risk: {risk}")

            elif risk.lower() == "medium":
                st.warning(f"🟡 Hallucination Risk: {risk}")

            elif risk.lower() == "high":
                st.error(f"🔴 Hallucination Risk: {risk}")

            else:
                st.info(f"Hallucination Risk: {risk}")
                            # ==========================================================
            # Strengths / Weaknesses / Suggestions
            # ==========================================================

            tab1, tab2, tab3 = st.tabs(
                [
                    "✅ Strengths",
                    "⚠️ Weaknesses",
                    "💡 Suggestions"
                ]
            )

            with tab1:

                strengths = report.get(
                    "strengths",
                    []
                )

                if strengths:

                    for item in strengths:

                        st.success(item)

                else:

                    st.info(
                        "No strengths available."
                    )

            with tab2:

                weaknesses = report.get(
                    "weaknesses",
                    []
                )

                if weaknesses:

                    for item in weaknesses:

                        st.warning(item)

                else:

                    st.success(
                        "No major weaknesses found."
                    )

            with tab3:

                suggestions = report.get(
                    "suggestions",
                    []
                )

                if suggestions:

                    for item in suggestions:

                        st.info(item)

                else:

                    st.success(
                        "No suggestions required."
                    )

            st.divider()

            # ==========================================================
            # Evaluation Summary
            # ==========================================================

            elapsed_time = round(
                time.perf_counter() - start_time,
                2
            )

            left, right = st.columns(2)

            with left:

                st.metric(
                    "⏱ Evaluation Time",
                    f"{elapsed_time} sec"
                )

            with right:

                st.metric(
                    "🤖 AI Model",
                    "Gemini 3.6 Flash"
                )

            st.divider()

            # ==========================================================
            # Download PDF
            # ==========================================================

            try:

                with open(
                    pdf_path,
                    "rb"
                ) as pdf:

                    st.download_button(
                        label="📄 Download Evaluation Report",
                        data=pdf,
                        file_name="ReasonBench_Report.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )

            except Exception as e:

                st.error(
                    f"Unable to open PDF: {e}"
                )

        else:

            st.error(
                "❌ Evaluation failed."
            )