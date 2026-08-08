import streamlit as st
from textwrap import dedent

def navbar():

    st.markdown(
        dedent("""
<div class="navbar">

    <div class="logo">
        🧠 ReasonBench AI
    </div>

    <div class="nav-right">
        Gemini 2.5
    </div>

</div>
"""),
        unsafe_allow_html=True
    )