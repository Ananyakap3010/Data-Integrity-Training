import sqlite3
import json
from pathlib import Path
import streamlit as st
from utils.session import calculate_level, calculate_rank

# -------------------------------------------------------
# Database Location
# -------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_FOLDER = ROOT_DIR / "database"
DB_FOLDER.mkdir(exist_ok=True)

DB_PATH = DB_FOLDER / "novacure.db"


# -------------------------------------------------------
# Database Connection
# -------------------------------------------------------

def get_connection():
    return sqlite3.connect(DB_PATH)


_database_initialized = False


def _ensure_database_initialized():
    global _database_initialized
    if not _database_initialized:
        initialize_database()
        _database_initialized = True


# -------------------------------------------------------
# Database Migration
# -------------------------------------------------------

def _ensure_progress_columns(cursor):
    cursor.execute("PRAGMA table_info(progress)")
    existing_columns = [row[1] for row in cursor.fetchall()]

    required_columns = [
        ("completed_modules", "TEXT", "'[]'"),
        ("collected_clues", "TEXT", "'[]'"),
        ("badges", "TEXT", "'[]'"),
        ("final_score", "INTEGER", "0"),
        ("assessment_passed", "INTEGER", "0"),
        ("certificate_ready", "INTEGER", "0"),
    ]

    for column_name, column_type, default_value in required_columns:
        if column_name not in existing_columns:
            cursor.execute(
                f"ALTER TABLE progress ADD COLUMN {column_name} {column_type} DEFAULT {default_value}"
            )


def _ensure_user_columns(cursor):
    cursor.execute("PRAGMA table_info(users)")
    existing_columns = [row[1] for row in cursor.fetchall()]

    if "email" not in existing_columns:
        cursor.execute(
            "ALTER TABLE users ADD COLUMN email TEXT"
        )


def _migrate_progress_schema(conn):
    cursor = conn.cursor()
    _ensure_progress_columns(cursor)
    _ensure_user_columns(cursor)
    conn.commit()


# -------------------------------------------------------
# Create Database
# -------------------------------------------------------

def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        email TEXT UNIQUE,

        password TEXT,

        organization TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS progress(

        user_id INTEGER PRIMARY KEY,

        xp INTEGER DEFAULT 0,

        level INTEGER DEFAULT 1,

        current_module INTEGER DEFAULT 1,

        completed_modules TEXT,

        collected_clues TEXT,

        badges TEXT

    )
    """)

    _ensure_progress_columns(cursor)
    _ensure_user_columns(cursor)

    conn.commit()
    conn.close()
# -------------------------------------------------------
# Register User
# -------------------------------------------------------

def register_user(name, email, password, organization):
    _ensure_database_initialized()

    conn = get_connection()
    cursor = conn.cursor()

    # Check if email already exists
    cursor.execute(
        """
        SELECT id
        FROM users
        WHERE email=?
        """,
        (email,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        return False, "EMAIL_EXISTS"

    cursor.execute(
        """
        INSERT INTO users
        (name, email, password, organization)

        VALUES (?, ?, ?, ?)
        """,
        (
            name,
            email,
            password,
            organization
        )
    )

    user_id = cursor.lastrowid

    cursor.execute(
        """
        INSERT INTO progress

        (
            user_id,
            xp,
            level,
            current_module,
            completed_modules,
            collected_clues,
            badges
        )

        VALUES(?,?,?,?,?,?,?)
        """,
        (
            user_id,
            0,
            1,
            1,
            json.dumps([]),
            json.dumps([]),
            json.dumps([])
        )
    )

    conn.commit()
    conn.close()

    return True, user_id


# -------------------------------------------------------
# Get User By Email
# -------------------------------------------------------

def get_user_by_email(email):

    _ensure_database_initialized()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email=?
        """,
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


# -------------------------------------------------------
# Login User
# -------------------------------------------------------

def login_user(email, password):

    _ensure_database_initialized()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            name,
            email,
            password,
            organization

        FROM users

        WHERE email=?
        """,
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user is None:
        return None, "EMAIL_NOT_FOUND"

    # user tuple:
    # 0=id
    # 1=name
    # 2=email
    # 3=password
    # 4=organization

    if user[3] != password:
        return None, "WRONG_PASSWORD"

    return user[0], "SUCCESS"
# -------------------------------------------------------
# Load Progress
# -------------------------------------------------------

def _json_list(value):
    if value is None or value == "":
        return []

    try:
        return json.loads(value)
    except (TypeError, ValueError):
        return []


def load_progress(user_id):
    """Load the investigator's stored progress into the current session."""
    _ensure_database_initialized()

    conn = get_connection()
    cursor = conn.cursor()
    _migrate_progress_schema(conn)

    cursor.execute(
        """
        SELECT
            xp,
            level,
            current_module,
            completed_modules,
            collected_clues,
            badges,
            final_score,
            assessment_passed,
            certificate_ready
        FROM progress
        WHERE user_id=?
        """,
        (user_id,)
    )

    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            "SELECT id FROM users WHERE id=?",
            (user_id,)
        )
        if cursor.fetchone() is not None:
            cursor.execute(
                """
                INSERT OR IGNORE INTO progress
                (user_id, xp, level, current_module, completed_modules, collected_clues, badges, final_score, assessment_passed, certificate_ready)
                VALUES(?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    user_id,
                    0,
                    1,
                    1,
                    json.dumps([]),
                    json.dumps([]),
                    json.dumps([]),
                    0,
                    0,
                    0,
                ),
            )
            conn.commit()
            row = (0, 1, 1, json.dumps([]), json.dumps([]), json.dumps([]), 0, 0, 0)

    conn.close()

    if row is None:
        return

    xp = row[0] or 0
    level = calculate_level(xp)
    st.session_state["xp"] = xp
    st.session_state["level"] = level
    st.session_state["rank"] = calculate_rank(level)
    st.session_state["current_module"] = row[2]
    st.session_state["completed_modules"] = _json_list(row[3])
    st.session_state["collected_clues"] = _json_list(row[4])
    st.session_state["badges"] = _json_list(row[5])
    st.session_state["final_score"] = row[6] or 0
    st.session_state["assessment_passed"] = bool(row[7])
    st.session_state["certificate_ready"] = bool(row[8])


# -------------------------------------------------------
# Save Progress
# -------------------------------------------------------

def save_progress(user_id):
    """Persist the current session progress back to the SQLite database."""
    _ensure_database_initialized()

    if user_id is None:
        return

    xp = st.session_state.get("xp", 0)
    level = calculate_level(xp)
    st.session_state["level"] = level
    st.session_state["rank"] = calculate_rank(level)

    conn = get_connection()
    cursor = conn.cursor()
    _migrate_progress_schema(conn)

    cursor.execute(
        """
        UPDATE progress
        SET
            xp=?,
            level=?,
            current_module=?,
            completed_modules=?,
            collected_clues=?,
            badges=?,
            final_score=?,
            assessment_passed=?,
            certificate_ready=?
        WHERE user_id=?
        """,
        (
            xp,
            level,
            st.session_state.get("current_module", 1),
            json.dumps(st.session_state.get("completed_modules", [])),
            json.dumps(st.session_state.get("collected_clues", [])),
            json.dumps(st.session_state.get("badges", [])),
            st.session_state.get("final_score", 0),
            int(st.session_state.get("assessment_passed", False)),
            int(st.session_state.get("certificate_ready", False)),
            user_id,
        )
    )

    conn.commit()
    conn.close()


# -------------------------------------------------------
# Logout
# -------------------------------------------------------

def logout_user():

    st.session_state.clear()