import streamlit as st
from streamlit_option_menu import option_menu


def sidebar():
    with st.sidebar:
        selected = option_menu(
            menu_title="🧠 ReasonBench AI",
            options=[
                "Home",
                "Benchmark",
                "Analytics",
                "History",
                "Reports",
                "About"
            ],
            icons=[
                "house",
                "cpu",
                "bar-chart",
                "clock-history",
                "file-earmark-pdf",
                "info-circle"
            ],
            menu_icon="robot",
            default_index=0,
            styles={
                "container": {
                    "padding": "10px",
                    "background-color": "#111827",
                },
                "icon": {
                    "color": "#4F8BF9",
                    "font-size": "18px",
                },
                "nav-link": {
                    "font-size": "16px",
                    "margin": "6px",
                    "border-radius": "10px",
                    "--hover-color": "#1E293B",
                },
                "nav-link-selected": {
                    "background-color": "#4F8BF9",
                },
            },
        )

    return selected