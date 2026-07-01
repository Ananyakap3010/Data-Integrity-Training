import streamlit as st
import time

def render_quiz(quiz_id: str, question: str, options: list, correct_index: int, xp_reward: int = 50):
    """
    Renders a multiple-choice knowledge check and awards XP if answered correctly.
    """
    st.markdown("---")
    st.markdown("### 🛑 Knowledge Check")
    
    # Initialize solved quizzes tracker
    if "solved_quizzes" not in st.session_state:
        st.session_state["solved_quizzes"] = []
        
    # Initialize XP if it doesn't exist
    if "xp" not in st.session_state:
        st.session_state["xp"] = 0
        
    # If they already solved this specific quiz, show success banner
    if quiz_id in st.session_state["solved_quizzes"]:
        st.success(f"✔️ Module Checkpoint Cleared. (+{xp_reward} XP Earned)")
        return
        
    st.write(question)
    
    with st.form(key=f"quiz_form_{quiz_id}"):
        user_choice = st.radio("Select the correct answer:", options, index=None)
        submitted = st.form_submit_button("Submit Answer")
        
        if submitted:
            if user_choice is None:
                st.warning("⚠️ Please select an option.")
            elif options.index(user_choice) == correct_index:
                st.session_state["solved_quizzes"].append(quiz_id)
                st.session_state["xp"] += xp_reward
                st.balloons()
                st.success("Correct! Accessing next security clearance...")
                time.sleep(2)
                st.rerun()
            else:
                st.error("❌ Incorrect. Please review the module material and try again.")