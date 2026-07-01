import streamlit as st
import time
from pathlib import Path


def load_markdown_content(file_path):
    """
    Reads a markdown (.md) file and returns its contents.
    """

    path = Path(file_path)

    if not path.exists():
        return f"⚠️ Markdown file not found: {file_path}"

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def show_loader(next_page):
    """Displays a simple loading screen before navigation."""

    st.title("🧬 Initializing NovaCure Investigation Portal")

    messages = [
        "🔐 Verifying Investigator Credentials...",
        "📂 Loading Laboratory Records...",
        "🧪 Connecting to Data Integrity Database...",
        "📁 Preparing Evidence Locker...",
        "✅ Investigation Ready..."
    ]

    progress = st.progress(0)

    status = st.empty()

    for i in range(100):

        if i < 20:
            status.info(messages[0])
        elif i < 40:
            status.info(messages[1])
        elif i < 60:
            status.info(messages[2])
        elif i < 80:
            status.info(messages[3])
        else:
            status.success(messages[4])

        time.sleep(0.02)
        progress.progress(i + 1)

    st.switch_page(next_page)