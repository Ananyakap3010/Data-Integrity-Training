# utils/auth.py
import streamlit as st
import time


def _initialize_session_progress():
    """Ensure core progress keys exist in session state."""
    defaults = {
        "xp": 0,
        "level": 1,
        "rank": "Level 1",
        "completed_modules": [],
        "collected_clues": [],
        "badges": [],
        "current_module": 1,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def authenticate_investigator(name: str, password: str, organization: str):
    """Authenticate the investigator and initialize session state."""

    if not name.strip():
        st.error("Please enter your name.")
        return False

    if not password.strip():
        st.error("Please enter your password.")
        return False

    with st.spinner("🔐 Authenticating Investigator..."):
        time.sleep(1)

    st.session_state["authenticated"] = True
    st.session_state["learner_name"] = name
    st.session_state["organization"] = organization
    st.session_state["password"] = password

    _initialize_session_progress()
    return True

def check_auth_guard():
    """Protects internal pages from unauthorized direct access."""
    if not st.session_state.get("authenticated", False):
        st.switch_page("pages/00_Login.py")


def require_authentication(redirect_page: str = "pages/00_Login.py"):
    """Blocks unauthenticated access and displays a thematic lockout card."""
    if not st.session_state.get("authenticated", False):
        st.markdown(
            """
            <style>
                [data-testid="stSidebarNav"] { display: none !important; }
            </style>
            <div style="background-color: #111827; border: 2px solid #FF4B4B; border-radius: 16px;
                        padding: 38px 30px; text-align: center; margin: 2rem auto; max-width: 620px;">
                <h1 style="color: #FF6B6B; margin-bottom: 0.5rem;">🔒 SECURE ACCESS LOCKED</h1>
                <p style="color: #E5E7EB; font-size: 1rem; margin-bottom: 1rem;">
                    ACCESS DENIED: Investigator credentials are required to continue.
                </p>
                <p style="color: #9CA3AF; font-size: 0.9rem; line-height: 1.6;">
                    Please authenticate through the NovaCure main terminal to unlock the training modules.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🔐 Proceed to NovaCure Main Terminal (Login)", use_container_width=True):
            st.switch_page(redirect_page)
        st.stop()
    return True
