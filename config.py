import streamlit as st

APP_NAME = "Excelra AI Learning Repository"
COURSE_NAME = "Data Integrity & Digital Transformation"
PRIMARY_COLOR = "#FF4FA3"
SECONDARY_COLOR = "#7C4DFF"
BACKGROUND_COLOR = "#FFF7FB"

def configure_page():
    st.set_page_config(
        page_title=APP_NAME,
        page_icon="🕵️",
        layout="wide",
        initial_sidebar_state="expanded",
    )