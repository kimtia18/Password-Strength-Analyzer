import sqlite3
import hashlib

DB_NAME = "password_history.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def password_exists(password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute(
        "SELECT * FROM password_history WHERE password_hash=?",
        (hashed,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def save_password(password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO password_history(password_hash) VALUES(?)",
            (hashed,)
        )

        conn.commit()

    except:
        pass

    conn.close()