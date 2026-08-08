import streamlit as st
from pathlib import Path
from datetime import datetime

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Reports",
    page_icon="📄",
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

st.title("📄 Benchmark Reports")

st.caption(
    "View and download generated benchmark reports."
)

st.divider()

# ==========================================================
# Reports Folder
# ==========================================================

reports_folder = Path("reports")

reports = sorted(
    reports_folder.glob("*.pdf"),
    reverse=True
)
# ==========================================================
# No Reports Found
# ==========================================================

if len(reports) == 0:

    st.warning(
        "No PDF reports have been generated yet."
    )

    st.stop()

# ==========================================================
# Statistics
# ==========================================================

st.subheader("📊 Report Statistics")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "📄 Total Reports",
        len(reports)
    )

with col2:

    latest = datetime.fromtimestamp(
        reports[0].stat().st_mtime
    ).strftime("%d %b %Y")

    st.metric(
        "🕒 Latest Report",
        latest
    )

st.divider()
# ==========================================================
# Reports List
# ==========================================================

st.subheader("📁 Available Reports")

for report in reports:

    modified = datetime.fromtimestamp(
        report.stat().st_mtime
    ).strftime("%d %b %Y • %I:%M %p")

    size = round(
        report.stat().st_size / 1024,
        2
    )

    with st.container(border=True):

        left, right = st.columns([4, 1])

        with left:

            st.write(f"**{report.name}**")

            st.caption(
                f"Modified: {modified}"
            )

            st.caption(
                f"Size: {size} KB"
            )

        with right:

            with open(report, "rb") as pdf:

                st.download_button(

                    label="📥 Download",

                    data=pdf,

                    file_name=report.name,

                    mime="application/pdf",

                    use_container_width=True,

                    key=report.name

                )

st.divider()

st.caption(
    "🧠 ReasonBench AI • Reports Center"
)