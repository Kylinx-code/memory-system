import sqlite3
from config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS knowledge_index (
    id TEXT PRIMARY KEY,
    file_path TEXT NOT NULL,
    title TEXT NOT NULL,
    tags TEXT,
    confidence REAL DEFAULT 0.5,
    status TEXT DEFAULT 'learning',
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS review_schedule (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    knowledge_id TEXT NOT NULL UNIQUE,
    next_review_at TEXT,
    review_count INTEGER DEFAULT 0,
    interval_level INTEGER DEFAULT 0,
    last_review_at TEXT,
    ease_factor REAL DEFAULT 2.5,
    FOREIGN KEY (knowledge_id) REFERENCES knowledge_index(id)
);

CREATE TABLE IF NOT EXISTS session_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at TEXT DEFAULT (datetime('now')),
    ended_at TEXT,
    topic TEXT,
    knowledge_extracted TEXT,  -- JSON array of knowledge IDs
    summary TEXT
);

CREATE TABLE IF NOT EXISTS knowledge_links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id TEXT NOT NULL,
    target_id TEXT NOT NULL,
    link_type TEXT DEFAULT 'related',
    strength REAL DEFAULT 0.5,
    FOREIGN KEY (source_id) REFERENCES knowledge_index(id),
    FOREIGN KEY (target_id) REFERENCES knowledge_index(id)
);
"""

def init_db():
    conn = sqlite3.connect(str(DB_PATH))
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()
