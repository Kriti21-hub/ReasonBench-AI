import streamlit as st
from history import load_history

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="ReasonBench AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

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
# Load History
# ==========================================================

history = load_history()

total_tests = len(history)

average_score = (
    round(history["Score"].mean(), 1)
    if total_tests > 0
    else 0
)

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:

    st.markdown(
        """
# 🤖 🧠

# ReasonBench AI
"""
    )

    st.caption(
        "AI Benchmark Platform"
    )

    st.divider()
        # ==========================================================
    # Project Statistics
    # ==========================================================

    st.subheader("📊 Project Stats")

    st.metric(
        "Benchmarks",
        total_tests
    )

    st.metric(
        "Average Score",
        f"{average_score}/100"
    )

    st.divider()

    # ==========================================================
    # About
    # ==========================================================

    with st.expander(
        "ℹ️ About ReasonBench AI",
        expanded=False
    ):

        st.markdown("""
### 🧠 ReasonBench AI

ReasonBench AI is an AI benchmarking platform designed to
evaluate the reasoning capabilities of Large Language Models
across multiple domains.

### 🚀 Features

- 🤖 AI Reasoning Evaluation
- 📊 Interactive Analytics Dashboard
- 📚 Benchmark History
- 📄 Automatic PDF Reports
- 📈 Performance Visualization
- 📥 CSV Export

### 💻 Tech Stack

- Python
- Streamlit
- Gemini AI
- Plotly
- ReportLab

### 👩‍💻 Developed By

Kriti Verma
Robotics & AI Engineering
""")

    st.divider()

    # ==========================================================
    # Version
    # ==========================================================

    st.caption("Version 1.0.0")
    # ==========================================================
# Hero Section
# ==========================================================

st.title("🧠 ReasonBench AI")

st.subheader(
    "AI Benchmark Platform"
)

st.write(
    """
Evaluate and compare AI reasoning performance across
multiple domains including Robotics, Coding, Logic,
Mathematics and Spatial Intelligence.

Generate professional evaluation reports, analyze
historical benchmark performance and visualize AI
reasoning quality through interactive dashboards.
"""
)

st.divider()

# ==========================================================
# Feature Cards
# ==========================================================

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🧠 AI Benchmark

Evaluate AI models using curated reasoning questions.

• Robotics

• Coding

• Logic

• Mathematics

• Spatial Intelligence
""")

with col2:

    st.success("""
### 📊 Analytics Dashboard

Monitor benchmark performance with interactive charts.

• Score Trends

• Category Analysis

• KPI Dashboard

• Performance Insights
""")

col3, col4 = st.columns(2)

with col3:

    st.warning("""
### 📚 Benchmark History

Store and filter every benchmark evaluation.

• Search History

• Filter Results

• CSV Export
""")

with col4:

    st.error("""
### 📄 PDF Reports

Automatically generate detailed evaluation reports.

• AI Response

• Evaluation Metrics

• Strengths & Weaknesses

• Suggestions
""")

st.divider()

# ==========================================================
# Live Dashboard
# ==========================================================

st.subheader("📈 Live Dashboard")

k1, k2, k3 = st.columns(3)

with k1:

    st.metric(
        "Benchmarks",
        total_tests
    )

with k2:

    st.metric(
        "Average Score",
        f"{average_score}/100"
    )

with k3:

    if total_tests > 0:

        highest = history["Score"].max()

    else:

        highest = 0

    st.metric(
        "Highest Score",
        highest
    )

st.divider()

# ==========================================================
# Workflow
# ==========================================================

st.subheader("⚙️ How It Works")

st.markdown("""
1️⃣ Select a benchmark category.

2️⃣ Choose the difficulty level.

3️⃣ Gemini generates a reasoning-based solution.

4️⃣ AI evaluator scores the response.

5️⃣ Analytics are updated automatically.

6️⃣ Download a professional PDF report.
""")

st.divider()

# ==========================================================
# Footer
# ==========================================================

st.caption(
    "🧠 ReasonBench AI • Built with Python, Streamlit, Gemini AI, Plotly & ReportLab"
)