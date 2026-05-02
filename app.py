import streamlit as st
import os

st.set_page_config(
    page_title="TRUVA — Üç Bin Yılın Hikâyesi",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Aggressively hide all Streamlit UI chrome
st.markdown("""
<style>
#MainMenu, header, footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
[data-testid="stHeader"],
.stDeployButton, .stAppDeployButton,
.reportview-container .main footer { display: none !important; }

html, body,
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stVerticalBlock"],
.main, .block-container,
.element-container,
section.main > div {
    margin: 0 !important;
    padding: 0 !important;
    background: #09090b !important;
    overflow: hidden !important;
    max-width: 100vw !important;
    width: 100vw !important;
}

iframe {
    border: none !important;
    display: block !important;
    margin: 0 !important;
    padding: 0 !important;
}
</style>
""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "truva.html")
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Use JavaScript to get actual viewport and set height dynamically
st.components.v1.html(
    html_content,
    height=720,   # 16:9 default — user can fullscreen
    scrolling=False,
)
