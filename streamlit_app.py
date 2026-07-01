# streamlit_app.py
import streamlit as st
from utils.session import init_session_state
from utils.storage import initialize_database

# 1. Global Page Configuration
st.set_page_config(
    page_title="Excelra AI Learning Repository",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Initialize Lifecycle Session Trackers


init_session_state()
initialize_database()

# 3. Route to Launch Page
# If they are not authenticated, force them to the Home page to start.
if not st.session_state.get("authenticated", False):
    st.switch_page("pages/00_Login.py")
