import streamlit as st


# =======================================================
# SESSION INITIALIZATION
# =======================================================

def init_session_state():
    """
    Initialize all session variables for the NovaCure
    Data Integrity Investigation Platform.
    """

    defaults = {

        # -------------------------
        # Authentication
        # -------------------------
        "authenticated": False,
        "learner_name": "",
        "organization": "NovaCure Pharmaceuticals",

        # -------------------------
        # Learning Progress
        # -------------------------
        "current_module": 1,
        "completed_modules": [],

        # -------------------------
        # Gamification
        # -------------------------
        "xp": 0,
        "level": 1,
        "rank": "Level 1",
        "badges": [],

        # -------------------------
        # Investigation
        # -------------------------
        "collected_clues": [],

        # -------------------------
        # Assessments
        # -------------------------
        "quiz_scores": {},
        "practice_score": 0,
        "final_score": 0,

        # -------------------------
        # Certificate
        # -------------------------
        "certificate_ready": False

    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# =======================================================
# XP SYSTEM
# =======================================================

def reward_xp(points):
    """
    Award XP and automatically update
    Level, Rank and Badges.
    """

    if points <= 0:
        return

    st.session_state.xp += points

    sync_level_from_xp()

    update_badges()


def calculate_level(xp: int) -> int:
    """
    100 XP = 1 Level
    """
    return max(1, (int(xp) // 100) + 1)


def calculate_rank(level: int) -> str:
    """
    Display learner rank.
    """
    return f"Level {level}"


def sync_level_from_xp():
    """
    Keep Level and Rank synchronized
    with current XP.
    """

    level = calculate_level(
        st.session_state.get("xp", 0)
    )

    st.session_state.level = level

    st.session_state.rank = calculate_rank(level)

    return level


# =======================================================
# COMPLETE MODULE
# =======================================================

def complete_module(module_number, xp_reward: int = 25):
    """
    Complete a module.

    XP is awarded ONLY ONCE.

    Returns
    -------
    True  -> First completion
    False -> Review Mode
    """

    if module_number not in st.session_state.completed_modules:

        st.session_state.completed_modules.append(module_number)

        reward_xp(xp_reward)

        st.session_state.current_module = module_number + 1

        return True

    # Already completed
    st.session_state.current_module = max(
        st.session_state.current_module,
        module_number + 1
    )

    return False


# =======================================================
# EVIDENCE
# =======================================================

def unlock_evidence(evidence):
    """
    Add evidence only once.
    """

    if evidence not in st.session_state.collected_clues:
        st.session_state.collected_clues.append(evidence)


# =======================================================
# BADGES
# =======================================================

def update_badges():
    """
    Unlock badges automatically
    based on XP.
    """

    if "badges" not in st.session_state:
        st.session_state.badges = []

    xp = st.session_state.get("xp", 0)

    milestones = [

        (50, "🌱 Investigation Rookie"),

        (100, "🔍 Evidence Collector"),

        (175, "🧩 Investigation Analyst"),

        (250, "⚖️ Investigation Specialist"),

        (325, "🏆 Chief Data Integrity Investigator"),

    ]

    for required_xp, badge in milestones:

        if xp >= required_xp and badge not in st.session_state.badges:

            st.session_state.badges.append(badge)

            st.toast(
                f"🏅 Badge Unlocked: {badge}"
            )