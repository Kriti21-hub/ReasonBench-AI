import streamlit as st


def metrics():

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "📚 Categories",
        "5"
    )

    c2.metric(
        "📝 Questions",
        "125"
    )

    c3.metric(
        "🎯 Levels",
        "4"
    )

    c4.metric(
        "🤖 Model",
        "Gemini"
    )