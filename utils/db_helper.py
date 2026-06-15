"""
db_helper.py — SQLite database helper for storing study history.

Provides simple functions to initialise the database, save queries,
and retrieve past study sessions so students can review them later.
"""

import sqlite3
import os
from datetime import datetime

# Database path — stored in the data/ directory
DB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
DB_PATH = os.path.join(DB_DIR, "study_history.db")


def _get_connection() -> sqlite3.Connection:
    """Return a connection to the SQLite database, creating it if needed."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the study_history table if it doesn't exist."""
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            feature     TEXT    NOT NULL,
            query_text  TEXT    NOT NULL,
            response    TEXT    NOT NULL,
            created_at  TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_query(feature: str, query_text: str, response: str) -> None:
    """
    Save a study query and its AI response to the database.

    Parameters
    ----------
    feature : str
        The feature used (e.g., 'Topic Explainer', 'Quiz Generator').
    query_text : str
        The user's original query or topic.
    response : str
        The AI-generated response.
    """
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO study_history (feature, query_text, response, created_at) "
        "VALUES (?, ?, ?, ?)",
        (feature, query_text, response, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()


def get_history(feature: str | None = None, limit: int = 20) -> list[dict]:
    """
    Retrieve past study queries from the database.

    Parameters
    ----------
    feature : str, optional
        Filter by feature name. If None, return all.
    limit : int
        Maximum number of records to return (newest first).

    Returns
    -------
    list[dict]
        List of history records as dictionaries.
    """
    conn = _get_connection()
    cursor = conn.cursor()

    if feature:
        cursor.execute(
            "SELECT * FROM study_history WHERE feature = ? "
            "ORDER BY created_at DESC LIMIT ?",
            (feature, limit),
        )
    else:
        cursor.execute(
            "SELECT * FROM study_history ORDER BY created_at DESC LIMIT ?",
            (limit,),
        )

    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def clear_history() -> None:
    """Delete all records from the study_history table."""
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM study_history")
    conn.commit()
    conn.close()


# Initialise the database on first import
init_db()
