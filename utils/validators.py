# utils/validators.py
import streamlit as st

def validate_audit_code(code: str):
    """Checks if the entered audit trace code matches the expected format (e.g., 'DI-XXXX')."""
    if len(code) == 6 and code.startswith("DI-") and code[3:].isdigit():
        return True
    return False

def check_progress_gate(required_chapter: int):
    """
    Prevents unauthorized page access. Redirects users to the last active chapter
    if they attempt to skip ahead in the URL.
    """
    if st.session_state.get("current_chapter", 0) < required_chapter:
        st.error("Access Restricted: Unauthorized chapter access detected.")
        if st.button("Return to Active Case"):
            st.switch_page("pages/00_Home.py")
        st.stop()