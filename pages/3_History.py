import streamlit as st
from history import load_history

# ==========================================
# Page Config
# ==========================================

st.set_page_config(
    page_title="History",
    page_icon="📚",
    layout="wide"
)

# ==========================================
# Load CSS
# ==========================================

try:
    with open("styles.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    pass

st.title("📚 Benchmark History")
st.caption("Browse and filter all previous benchmark evaluations.")

st.divider()

# ==========================================
# Load History
# ==========================================

history = load_history()

if history.empty:
    st.warning("No benchmark history found.")
    st.stop()

# ==========================================
# Filters
# ==========================================

st.subheader("🔍 Filter History")

col1, col2, col3 = st.columns(3)

with col1:
    category = st.selectbox(
        "📂 Category",
        ["All"] + sorted(history["Category"].unique().tolist())
    )

with col2:
    difficulty = st.selectbox(
        "🎯 Difficulty",
        ["All"] + sorted(history["Difficulty"].unique().tolist())
    )

with col3:
    min_score = st.slider(
        "⭐ Minimum Score",
        0,
        100,
        0
    )

filtered = history.copy()

if category != "All":
    filtered = filtered[
        filtered["Category"] == category
    ]

if difficulty != "All":
    filtered = filtered[
        filtered["Difficulty"] == difficulty
    ]

filtered = filtered[
    filtered["Score"] >= min_score
]

st.divider()

# ==========================================
# Summary
# ==========================================

total = len(filtered)
average = round(filtered["Score"].mean(), 1) if total else 0
highest = filtered["Score"].max() if total else 0

c1, c2, c3 = st.columns(3)

c1.metric("📚 Records", total)
c2.metric("🏆 Average Score", average)
c3.metric("⭐ Highest Score", highest)

st.divider()

# ==========================================
# History Table
# ==========================================

st.subheader("📋 Evaluation Records")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==========================================
# Download CSV
# ==========================================

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Filtered CSV",
    csv,
    "Filtered_History.csv",
    "text/csv",
    use_container_width=True
)

st.divider()

# ==========================================
# Reset Filters
# ==========================================

if st.button(
    "🔄 Reset Filters",
    use_container_width=True
):
    st.rerun()