import sqlite3
import json
from typing import Optional
from config import DB_PATH
from db.schema import init_db

def get_conn():
    return sqlite3.connect(str(DB_PATH))

def insert_knowledge(knowledge_id: str, file_path: str, title: str, tags: list, confidence: float = 0.5):
    conn = get_conn()
    conn.execute(
        "INSERT OR REPLACE INTO knowledge_index (id, file_path, title, tags, confidence) VALUES (?, ?, ?, ?, ?)",
        (knowledge_id, file_path, title, json.dumps(tags), confidence)
    )
    conn.commit()
    conn.close()

def get_knowledge_by_id(knowledge_id: str) -> Optional[dict]:
    conn = get_conn()
    row = conn.execute("SELECT * FROM knowledge_index WHERE id = ?", (knowledge_id,)).fetchone()
    conn.close()
    if row:
        return {
            "id": row[0], "file_path": row[1], "title": row[2],
            "tags": json.loads(row[3]), "confidence": row[4],
            "status": row[5], "created_at": row[6], "updated_at": row[7]
        }
    return None

def list_knowledge(status: Optional[str] = None) -> list:
    conn = get_conn()
    if status:
        rows = conn.execute("SELECT * FROM knowledge_index WHERE status = ?", (status,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM knowledge_index").fetchall()
    conn.close()
    return [{"id": r[0], "title": r[2], "tags": json.loads(r[3]), "status": r[5]} for r in rows]

def schedule_review(knowledge_id: str, next_review_at: str):
    conn = get_conn()
    conn.execute(
        "INSERT OR REPLACE INTO review_schedule (knowledge_id, next_review_at, interval_level) VALUES (?, ?, 0)",
        (knowledge_id, next_review_at)
    )
    conn.commit()
    conn.close()
