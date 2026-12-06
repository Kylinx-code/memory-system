import pytest
import sqlite3
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / "memory-system"))

from db.schema import init_db
from db.operations import insert_knowledge, get_knowledge_by_id, list_knowledge

def test_init_db_creates_tables():
    init_db()
    conn = sqlite3.connect(Path.home() / ".memory-system" / "memory.db")
    tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    table_names = [t[0] for t in tables]
    assert "knowledge_index" in table_names
    assert "review_schedule" in table_names
    assert "session_log" in table_names
    assert "knowledge_links" in table_names
    conn.close()

def test_insert_and_get_knowledge():
    insert_knowledge("k-test-001", "knowledge/test.md", "测试概念", ["测试", "学习"], 0.8)
    result = get_knowledge_by_id("k-test-001")
    assert result is not None
    assert result["title"] == "测试概念"
    assert result["tags"] == ["测试", "学习"]
    assert result["confidence"] == 0.8

def test_list_knowledge():
    insert_knowledge("k-test-002", "knowledge/test2.md", "概念B", ["标签"], 0.6)
    results = list_knowledge()
    assert len(results) >= 1
    titles = [r["title"] for r in results]
    assert "概念B" in titles
