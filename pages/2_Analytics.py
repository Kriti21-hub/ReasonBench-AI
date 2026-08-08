import streamlit as st
import plotly.express as px
from history import load_history

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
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
# Header
# ==========================================================

st.title("📊 Analytics Dashboard")
st.caption("Visualize AI Benchmark Performance")

st.divider()

# ==========================================================
# Load History
# ==========================================================

history = load_history()

if history.empty:
    st.warning("No benchmark history found.")
    st.stop()

# ==========================================================
# KPI Values
# ==========================================================

total_tests = len(history)

average_score = round(
    history["Score"].mean(),
    1
)

highest_score = history["Score"].max()

lowest_score = history["Score"].min()

# ==========================================================
# KPI Cards
# ==========================================================

st.subheader("📈 Performance Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "📚 Total Tests",
        total_tests
    )

with c2:
    st.metric(
        "🏆 Average Score",
        average_score
    )

with c3:
    st.metric(
        "⭐ Highest Score",
        highest_score
    )

with c4:
    st.metric(
        "📉 Lowest Score",
        lowest_score
    )

st.divider()
# ==========================================================
# Score Trend
# ==========================================================

st.subheader("📈 Score Trend")

history["Attempt"] = range(1, len(history) + 1)

fig = px.line(
    history,
    x="Attempt",
    y="Score",
    markers=True,
    line_shape="spline",
    title="Performance Over Time"
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5,
    height=450
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# ==========================================================
# Category & Difficulty Distribution
# ==========================================================

col1, col2 = st.columns(2)

# -----------------------------
# Category Distribution
# -----------------------------

with col1:

    st.subheader("📂 Category Distribution")

    category_counts = (
        history["Category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = [
        "Category",
        "Count"
    ]

    fig = px.pie(
        category_counts,
        names="Category",
        values="Count",
        hole=0.55,
        title="Category Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        title_x=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------------
# Difficulty Distribution
# -----------------------------

with col2:

    st.subheader("🎯 Difficulty Distribution")

    difficulty_counts = (
        history["Difficulty"]
        .value_counts()
        .reset_index()
    )

    difficulty_counts.columns = [
        "Difficulty",
        "Count"
    ]

    fig = px.bar(
        difficulty_counts,
        x="Difficulty",
        y="Count",
        color="Difficulty",
        text_auto=True,
        title="Difficulty Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        title_x=0.5,
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ==========================================================
# Average Score by Category
# ==========================================================

st.subheader("🏆 Average Score by Category")

category_scores = (
    history
    .groupby("Category")["Score"]
    .mean()
    .reset_index()
)

fig = px.bar(
    category_scores,
    x="Category",
    y="Score",
    color="Score",
    text_auto=".1f",
    title="Average Score by Category"
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5,
    coloraxis_showscale=False,
    height=450
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()
# ==========================================================
# AI Performance Summary
# ==========================================================

st.subheader("🧠 AI Performance Summary")

best_category = (
    history.groupby("Category")["Score"]
    .mean()
    .idxmax()
)

best_score = (
    history.groupby("Category")["Score"]
    .mean()
    .max()
)

st.info(f"""
### 📊 Benchmark Insights

🏆 **Best Performing Category:** {best_category}

⭐ **Best Category Average:** {best_score:.1f}/100

📚 **Total Benchmarks:** {total_tests}

📈 **Overall Average Score:** {average_score}/100

🚀 Your benchmark dataset continues to grow. Keep evaluating across different reasoning categories for better insights.
""")

st.divider()

# ==========================================================
# Category Leaderboard
# ==========================================================

st.subheader("🥇 Category Leaderboard")

leaderboard = (
    history
    .groupby("Category")["Score"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

leaderboard.columns = [
    "Category",
    "Average Score"
]

leaderboard["Rank"] = range(
    1,
    len(leaderboard) + 1
)

leaderboard = leaderboard[
    ["Rank", "Category", "Average Score"]
]

st.dataframe(
    leaderboard,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==========================================================
# Evaluation History
# ==========================================================

st.subheader("📋 Benchmark History")

st.dataframe(
    history,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==========================================================
# Download CSV
# ==========================================================

csv = history.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Benchmark History",
    data=csv,
    file_name="Benchmark_History.csv",
    mime="text/csv",
    use_container_width=True
)

st.divider()

# ==========================================================
# Footer
# ==========================================================

st.caption(
    "🧠 ReasonBench AI • Analytics Dashboard • Built with Streamlit + Plotly"
)