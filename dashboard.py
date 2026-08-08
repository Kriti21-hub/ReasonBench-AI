import streamlit as st
import pandas as pd
import plotly.express as px


def show_dashboard(history):

    st.divider()

    st.header("📊 Analytics Dashboard")

    if history.empty:
        st.info("No evaluation history available.")
        return

    # --------------------------
    # KPI Cards
    # --------------------------

    avg_score = round(history["Score"].mean(), 2)
    highest = history["Score"].max()
    lowest = history["Score"].min()
    total = len(history)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("⭐ Average", avg_score)
    c2.metric("🏆 Highest", highest)
    c3.metric("📉 Lowest", lowest)
    c4.metric("📝 Evaluations", total)

    st.divider()

    # --------------------------
    # Score Trend
    # --------------------------

    st.subheader("📈 Score Trend")

    trend = history.copy()
    trend["Evaluation"] = range(1, len(trend) + 1)

    fig = px.line(
        trend,
        x="Evaluation",
        y="Score",
        markers=True,
        title="Evaluation Scores Over Time"
    )

    st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Category Performance
    # --------------------------

    st.subheader("📊 Average Score by Category")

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
        text_auto=".2f",
        title="Average Score by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Difficulty Distribution
    # --------------------------

    st.subheader("🥧 Difficulty Distribution")

    fig = px.pie(
        history,
        names="Difficulty",
        title="Difficulty Levels Attempted"
    )

    st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Score Distribution
    # --------------------------

    st.subheader("📉 Score Distribution")

    fig = px.histogram(
        history,
        x="Score",
        nbins=10,
        title="Distribution of Scores"
    )

    st.plotly_chart(fig, use_container_width=True)