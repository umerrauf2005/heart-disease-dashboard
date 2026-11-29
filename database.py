"""Database module: stores registered users in a SQLite database.

Passwords are NEVER stored in plain text — we store a PBKDF2-SHA256 hash
plus a unique salt per user.
"""

import hashlib
import os
import sqlite3

DB_NAME = "users.db"


def get_connection():
    """Create and return a connection to the SQLite database."""
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def create_users_table():
    """Create the users table if it does not exist yet."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def hash_password(password, salt=None):
    """Hash a password with PBKDF2-SHA256. Returns (hash, salt)."""
    if salt is None:
        salt = os.urandom(16).hex()
    hashed = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 100000
    ).hex()
    return hashed, salt


def add_user(name, email, password):
    """Register a new user. Returns (success, message)."""
    hashed, salt = hash_password(password)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (name, email, password_hash, salt) VALUES (?, ?, ?, ?)",
            (name, email.lower(), hashed, salt),
        )
        conn.commit()
        return True, "Account created successfully!"
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."
    finally:
        conn.close()


def verify_user(email, password):
    """Check login credentials against the stored records.

    Returns the user's name on success, or None on failure.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT name, password_hash, salt FROM users WHERE email = ?",
        (email.lower(),),
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    name, stored_hash, salt = row
    hashed, _ = hash_password(password, salt)
    if hashed == stored_hash:
        return name
    return None
