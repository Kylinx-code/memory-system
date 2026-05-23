import uuid
from datetime import datetime, timezone
from pathlib import Path
from config import KNOWLEDGE_DIR

def generate_id() -> str:
    return f"k-{datetime.now(timezone.utc).strftime('%Y%m%d')}-{uuid.uuid4().hex[:4]}"

def note_frontmatter(id: str, title: str, tags: list[str], source: str = "conversation", confidence: float = 0.5) -> str:
    tags_str = ", ".join(tags)
    return f"""---
id: {id}
title: {title}
tags: [{tags_str}]
source: {source}
created: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
confidence: {confidence}
status: learning
---
"""

def note_template(id: str, title: str, tags: list[str], core: str, details: list[str], understanding: str, links: list[str]) -> str:
    fm = note_frontmatter(id, title, tags)
    details_md = "\n".join(f"- {d}" for d in details) if details else ""
    links_md = "\n".join(f"- [[{l}]]" for l in links) if links else ""
    return f"""{fm}
# {title}

## 核心概念
{core}

## 关键细节
{details_md}

## 关联知识
{links_md}

## 我的理解
{understanding}
"""

def save_note(filename: str, content: str) -> Path:
    path = KNOWLEDGE_DIR / filename
    path.write_text(content, encoding="utf-8")
    return path
