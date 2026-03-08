# database.py

import sqlite3
import hashlib
import streamlit as st


def get_connection():
    conn = sqlite3.connect("users.db")
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            college TEXT,
            department TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(full_name, email, password, college, department):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        hashed = hash_password(password)
        cursor.execute("""
            INSERT INTO users (full_name, email, password, college, department)
            VALUES (?, ?, ?, ?, ?)
        """, (full_name, email, hashed, college, department))
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        return False, "Email already exists!"
    finally:
        conn.close()


def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed = hash_password(password)
    cursor.execute("""
        SELECT * FROM users WHERE email = ? AND password = ?
    """, (email, hashed))
    user = cursor.fetchone()
    conn.close()
    if user:
        return True, user
    return False, None


def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()
    return user


def auto_login():
    """Check if user credentials are stored in session and restore login."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    # Try to restore from query params
    if not st.session_state.logged_in:
        try:
            params = st.query_params
            if "email" in params:
                email = params["email"]
                user = get_user_by_email(email)
                if user:
                    st.session_state.logged_in   = True
                    st.session_state.user        = user
                    st.session_state.user_name   = user[1]
                    st.session_state.user_email  = user[2]
                    st.session_state.college     = user[4]
                    st.session_state.department  = user[5]
        except Exception:
            pass


# Initialize database on import
create_tables()