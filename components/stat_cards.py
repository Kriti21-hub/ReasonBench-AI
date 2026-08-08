import streamlit as st

cards = [

("📚","Categories","5"),

("📝","Questions","125"),

("🎯","Difficulty","4"),

("🤖","Model","Gemini")

]

def stats():

    html = '<div class="stats-grid">'

    for icon,title,value in cards:

        html += f"""

        <div class="stat-card">

            <div class="stat-icon">{icon}</div>

            <div class="stat-value">

                {value}

            </div>

            <div class="stat-title">

                {title}

            </div>

        </div>

        """

    html += "</div>"

    st.markdown(html,unsafe_allow_html=True)