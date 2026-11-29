"""Authentication module: login and signup forms with input validation."""

import re

import streamlit as st

from database import add_user, verify_user

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def is_valid_email(email):
    """Return True if the email looks like a real email address."""
    return re.match(EMAIL_REGEX, email) is not None


def render_login():
    """Show the login form. Returns the user's name on successful login."""
    st.subheader("Login")
    with st.form("login_form"):
        email = st.text_input("Email", placeholder="you@example.com")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", width="stretch")

    if submitted:
        if not email or not password:
            st.error("Please fill in all fields.")
        elif not is_valid_email(email):
            st.error("Please enter a valid email address.")
        else:
            name = verify_user(email, password)
            if name:
                st.success(f"Welcome back, {name}!")
                return name
            st.error("Invalid email or password.")
    return None


def render_signup():
    """Show the signup form with input validation."""
    st.subheader("Sign Up")
    with st.form("signup_form"):
        name = st.text_input("Full Name", placeholder="Ali Khan")
        email = st.text_input("Email", placeholder="you@example.com")
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")
        submitted = st.form_submit_button("Create Account", width="stretch")

    if submitted:
        if not name or not email or not password or not confirm:
            st.error("Please fill in all fields.")
        elif not is_valid_email(email):
            st.error("Please enter a valid email address.")
        elif len(password) < 6:
            st.error("Password must be at least 6 characters long.")
        elif password != confirm:
            st.error("Passwords do not match.")
        else:
            success, message = add_user(name, email, password)
            if success:
                st.success(message + " Please login using the Login tab.")
            else:
                st.error(message)
