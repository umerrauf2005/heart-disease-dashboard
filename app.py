"""Heart Disease Risk Dashboard -- main Streamlit application.

Run with:  streamlit run app.py
"""

import streamlit as st

from auth import render_login, render_signup
from dashboard import about_page, overview_page, prediction_page, trends_page
from database import create_users_table

st.set_page_config(
    page_title="Heart Disease Risk Dashboard",
    page_icon="heart",
    layout="wide",
)

# Make sure the users table exists in the database
create_users_table()

if "user" not in st.session_state:
    st.session_state.user = None


def logout():
    """Log the current user out."""
    st.session_state.user = None


# ---------------- Authentication (users must login first) ----------------
if st.session_state.user is None:
    st.title("Heart Disease Risk Dashboard")
    st.write("Please login or create an account to access the dashboard.")

    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        name = render_login()
        if name:
            st.session_state.user = name
            st.rerun()

    with signup_tab:
        render_signup()

# ---------------- Dashboard (only for logged-in users) ----------------
else:
    st.sidebar.title(f"Hello, {st.session_state.user.split()[0]}")
    page = st.sidebar.radio("Navigation", ["Overview", "Trends", "Prediction", "About"])
    st.sidebar.button("Logout", on_click=logout)

    if page == "Overview":
        overview_page()
    elif page == "Trends":
        trends_page()
    elif page == "Prediction":
        prediction_page()
    else:
        about_page()
