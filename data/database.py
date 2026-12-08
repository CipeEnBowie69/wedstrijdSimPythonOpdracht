import sqlite3
from config import DB_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON") #ensures FK must exist when reffed
    return conn

def create_tables():
    conn = get_connection()
    try:
        conn.execute("""
                     CREATE TABLE IF NOT EXISTS teams (
                         id         INTEGER PRIMARY KEY,
                         name       TEXT    NOT NULL UNIQUE,
                         ATTACK     INTEGER NOT NULL,
                         DEFENSE    INTEGER NOT NULL
                     )
                """)
        conn.execute("""
                     CREATE TABLE IF NOT EXISTS matches (
                         id         INTEGER PRIMARY KEY,
                         home_id    INTEGER NOT NULL REFERENCES teams(id),
                         away_id    INTEGER NOT NULL REFERENCES teams(id),
                         matchday   INTEGER NOT NULL,
                         home_goals INTEGER,
                         away_goals INTEGER,
                         CHECK (home_id <> away_id)
                     )
                """)
        conn.commit()
    finally:
        conn.close()