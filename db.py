import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "security.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT,
            count INTEGER,
            source_ip TEXT,
            level TEXT,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_event(event_type, count, source_ip, level, message):
    conn = get_connection()

    conn.execute(
        """INSERT INTO events
        (event_type, count, source_ip, level, message)
        VALUES (?, ?, ?, ?, ?)""",
        (event_type, count, source_ip, level, message)
    )

    conn.commit()
    conn.close()


def get_events():
    conn = get_connection()

    rows = conn.execute(
        "SELECT * FROM events ORDER BY id DESC"
    ).fetchall()

    conn.close()
    return rows


def get_stats():
    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM events"
    ).fetchone()[0]

    high = conn.execute(
        "SELECT COUNT(*) FROM events WHERE level='HIGH'"
    ).fetchone()[0]

    medium = conn.execute(
        "SELECT COUNT(*) FROM events WHERE level='MEDIUM'"
    ).fetchone()[0]

    conn.close()

    return {
        "total": total,
        "high": high,
        "medium": medium
    }


def clear_events():
    conn = get_connection()

    conn.execute("DELETE FROM events")

    conn.commit()
    conn.close()