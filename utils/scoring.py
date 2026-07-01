# utils/scoring.py
import streamlit as st

def record_quiz_result(quiz_id: str, passed_on_first_try: bool):
    """Logs the outcome of a knowledge check to calculate final accuracy."""
    scores = st.session_state.get("quiz_scores", {})
    
    # Only record the first attempt to prevent score manipulation
    if quiz_id not in scores:
        scores[quiz_id] = passed_on_first_try
        st.session_state["quiz_scores"] = scores

def calculate_final_accuracy() -> int:
    """Calculates the percentage of quizzes passed on the first attempt."""
    scores = st.session_state.get("quiz_scores", {})
    
    if not scores:
        return 0
        
    total_quizzes = len(scores)
    passed_quizzes = sum(1 for passed in scores.values() if passed)
    
    accuracy = (passed_quizzes / total_quizzes) * 100
    return int(accuracy)

def is_ready_for_final_investigation() -> bool:
    """Checks if the learner has gathered enough evidence to trigger the finale."""
    required_chapters = 6
    current = st.session_state.get("current_chapter", 0)
    return current >= required_chapters