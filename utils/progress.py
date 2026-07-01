# utils/progress.py
import streamlit as st
import json
import os

PROGRESS_FILE = "data/progress.json"

def get_progress():
    """Reads the user's current progress from JSON."""
    if not os.path.exists(PROGRESS_FILE):
        # Default starting state
        return {"unlocked_chapters": [1], "xp": 0, "badges": []}
    
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        # File exists but is empty or invalid — restore defaults and overwrite file
        default = {"unlocked_chapters": [1], "xp": 0, "badges": []}
        save_progress(default)
        return default

def save_progress(progress_data):
    """Writes updated progress to JSON."""
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress_data, f, indent=4)

def award_xp(amount: int, reason: str = ""):
    """Adds XP to the JSON save file and triggers UI level-ups."""
    data = get_progress()
    
    # Calculate old level before adding XP
    old_level = (data["xp"] // 100) + 1
    
    # Add new XP and save
    data["xp"] += amount
    save_progress(data)
    
    # Sync with Streamlit session state so the UI updates instantly
    st.session_state["xp"] = data["xp"]
    
    # Calculate new level
    new_level = (data["xp"] // 100) + 1
    
    if new_level > old_level:
        st.toast(f"🎉 LEVEL UP! You are now a Level {new_level} Investigator!", icon="🏆")
    else:
        st.toast(f"+{amount} XP! {reason}", icon="✨")

def unlock_chapter(chapter_num: int):
    """Unlocks the next chapter, saves to JSON, and shows a UI toast."""
    data = get_progress()
    
    if chapter_num not in data["unlocked_chapters"]:
        # Update backend
        data["unlocked_chapters"].append(chapter_num)
        save_progress(data)
        
        # Update frontend
        st.session_state["unlocked_chapters"] = data["unlocked_chapters"]
        st.toast(f"🔓 Chapter {chapter_num} Unlocked!", icon="📂")