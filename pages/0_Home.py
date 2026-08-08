import streamlit as st
from pathlib import Path
from history import load_history


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="ReasonBench AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"
LOGO_PATH = ASSETS_DIR / "reasonbench_logo.png"
CSS_PATH = BASE_DIR / "styles.css"


# ==========================================================
# LOAD CSS
# ==========================================================

if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


# ==========================================================
# LOAD HISTORY SAFELY
# ==========================================================

try:
    history = load_history()

    if history is None or history.empty:
        total_tests = 0
        average_score = 0
        total_reports = 0
    else:
        total_tests = len(history)

        if "Score" in history.columns:
            average_score = round(
                history["Score"].mean(),
                1
            )
        else:
            average_score = 0

        total_reports = total_tests

except Exception:
    total_tests = 0
    average_score = 0
    total_reports = 0


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("### 🧠 ReasonBench AI")
    st.caption("AI Benchmark Platform")

    st.divider()

    if LOGO_PATH.exists():
        st.image(
            str(LOGO_PATH),
            width=180
        )

    st.markdown("## ReasonBench **AI**")
    st.caption("AI Benchmark Platform")

    st.divider()


# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown("<div class='hero-section'>", unsafe_allow_html=True)

if LOGO_PATH.exists():
    st.image(
        str(LOGO_PATH),
        width=240
    )

st.markdown(
    """
    # ReasonBench <span class="gradient-text">AI</span>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    ### Benchmark • Evaluate • Compare AI Models
    """
)

st.markdown(
    """
    A modern AI benchmarking platform that evaluates reasoning
    performance across multiple domains including **Robotics,
    Coding, Logic, Mathematics and Spatial Intelligence.**
    """
)

st.markdown("</div>", unsafe_allow_html=True)


# ==========================================================
# MAIN BUTTONS
# ==========================================================

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "🚀  Start Benchmark",
        use_container_width=True,
        key="start_benchmark"
    ):
        st.switch_page("pages/1_Benchmark.py")


with col2:
    if st.button(
        "📊  Analytics Dashboard",
        use_container_width=True,
        key="analytics_dashboard"
    ):
        st.switch_page("pages/2_Analytics.py")


st.divider()


# ==========================================================
# LIVE STATISTICS
# ==========================================================

st.markdown("## 📈 Live Statistics")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        label="📚 Total Benchmarks",
        value=total_tests
    )

with c2:
    st.metric(
        label="🏆 Average Score",
        value=average_score
    )

with c3:
    st.metric(
        label="📄 Reports",
        value=total_reports
    )

with c4:
    st.metric(
        label="🤖 AI Model",
        value="Gemini"
    )


st.divider()


# ==========================================================
# PLATFORM FEATURES
# ==========================================================

st.markdown("## ✨ Platform Features")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):
        st.markdown("### 🧠 AI Benchmarking")

        st.write(
            """
            Evaluate AI reasoning across **Robotics, Coding, Logic,
            Mathematics and Spatial Reasoning** using a structured
            evaluation framework.
            """
        )

    with st.container(border=True):
        st.markdown("### 📊 Analytics Dashboard")

        st.write(
            """
            Track benchmark scores, visualize trends, compare
            categories and gain insights through interactive charts.
            """
        )


with col2:

    with st.container(border=True):
        st.markdown("### 📄 PDF Reports")

        st.write(
            """
            Generate professional benchmark reports containing
            scores, strengths, weaknesses and recommendations.
            """
        )

    with st.container(border=True):
        st.markdown("### 📚 Benchmark History")

        st.write(
            """
            Store every evaluation automatically, review previous
            benchmarks and track your complete benchmarking history.
            """
        )


st.divider()


# ==========================================================
# HOW IT WORKS
# ==========================================================

st.markdown("## ⚙️ How It Works")

step1, step2, step3, step4 = st.columns(4)

with step1:
    st.markdown("### 01")
    st.markdown("#### 🎯 Select Benchmark")
    st.write(
        "Choose a reasoning category and difficulty level."
    )

with step2:
    st.markdown("### 02")
    st.markdown("#### 🤖 AI Response")
    st.write(
        "Gemini solves the selected benchmark question."
    )

with step3:
    st.markdown("### 03")
    st.markdown("#### 🧠 AI Evaluation")
    st.write(
        "ReasonBench evaluates correctness, completeness, "
        "clarity, efficiency and edge cases."
    )

with step4:
    st.markdown("### 04")
    st.markdown("#### 📊 Results")
    st.write(
        "Generate reports, visualize analytics and track history."
    )


st.divider()


# ==========================================================
# EVALUATION CRITERIA
# ==========================================================

st.markdown("## 🧩 Evaluation Criteria")

criteria1, criteria2, criteria3, criteria4, criteria5 = st.columns(5)

with criteria1:
    st.markdown("### 🎯")
    st.markdown("**Correctness**")
    st.caption("Logical accuracy")

with criteria2:
    st.markdown("### 🧩")
    st.markdown("**Completeness**")
    st.caption("Coverage of the problem")

with criteria3:
    st.markdown("### 💡")
    st.markdown("**Clarity**")
    st.caption("Quality of explanation")

with criteria4:
    st.markdown("### ⚡")
    st.markdown("**Efficiency**")
    st.caption("Solution effectiveness")

with criteria5:
    st.markdown("### 🛡️")
    st.markdown("**Edge Cases**")
    st.caption("Robustness of reasoning")


st.divider()


# ==========================================================
# TECH STACK
# ==========================================================

st.markdown("## 🛠 Built With")

tech1, tech2, tech3, tech4, tech5 = st.columns(5)

with tech1:
    st.markdown("### 🐍 Python")

with tech2:
    st.markdown("### 🎈 Streamlit")

with tech3:
    st.markdown("### 🤖 Gemini AI")

with tech4:
    st.markdown("### 📊 Plotly")

with tech5:
    st.markdown("### 📄 FPDF")


st.divider()


# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    """
    <div class="footer">
        <h3>🧠 ReasonBench AI</h3>
        <p>Benchmark • Evaluate • Compare</p>
        <p>Built with Streamlit, Gemini AI and Python</p>
        <p>© 2026 Kriti Verma</p>
    </div>
    """,
    unsafe_allow_html=True
)