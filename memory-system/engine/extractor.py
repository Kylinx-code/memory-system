import json
import re
from datetime import datetime, timezone, timedelta
from knowledge.note import generate_id, note_template, save_note
from db.operations import insert_knowledge, schedule_review

def extract_knowledge_from_dialogue(dialogue: str) -> list:
    """
    Analyze dialogue text and extract knowledge points.
    Uses rule-based extraction as a baseline; can be enhanced with LLM calls.
    Returns list of extracted knowledge dicts.
    """
    extracted = []

    # Rule 1: Detect explicit concept introductions (e.g., "XX 是...", "XX 指的是...")
    concept_pattern = re.compile(r'([\u4e00-\u9fff\w]+)[（(]([\w\s]+)[）)]?\s*(?:是|指的是|即|定义为)\s*(.+?)(?:[。\n]|$)')
    for m in concept_pattern.finditer(dialogue):
        name = m.group(1).strip()
        definition = m.group(3).strip()
        if len(name) >= 2 and len(definition) >= 5:
            extracted.append({
                "title": name,
                "core": definition,
                "details": [],
                "tags": ["概念提取"]
            })

    # Rule 2: Detect numbered/listed key points
    bullet_pattern = re.compile(r'(?:^|\n)\s*(?:[-•\d]+[.、)])\s*(.+?)(?:\n|$)', re.MULTILINE)
    bullets = bullet_pattern.findall(dialogue)
    if bullets and len(bullets) >= 3:
        extracted.append({
            "title": "对话要点",
            "core": f"包含 {len(bullets)} 个关键点",
            "details": bullets[:5],
            "tags": ["要点汇总"]
        })

    return extracted

def process_extraction(dialogue: str) -> list:
    """
    Full pipeline: extract → save to markdown → index in db → schedule review.
    Returns list of created knowledge IDs.
    """
    items = extract_knowledge_from_dialogue(dialogue)
    created_ids = []

    for item in items:
        kid = generate_id()
        filename = f"{kid}.md"
        content = note_template(
            id=kid,
            title=item["title"],
            tags=item.get("tags", []),
            core=item["core"],
            details=item.get("details", []),
            understanding="",
            links=[]
        )
        save_note(filename, content)
        insert_knowledge(kid, f"knowledge/{filename}", item["title"], item.get("tags", []), 0.5)

        # Schedule first review in 1 day
        next_review = (datetime.now(timezone.utc) + timedelta(days=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
        schedule_review(kid, next_review)

        created_ids.append(kid)

    return created_ids
