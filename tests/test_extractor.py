import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "memory-system"))

from engine.extractor import extract_knowledge_from_dialogue, process_extraction

def test_extract_concept_definition():
    dialogue = "艾宾浩斯遗忘曲线（Ebbinghaus Forgetting Curve）是指遗忘在学习后立即开始，且速度不均匀的规律。"
    results = extract_knowledge_from_dialogue(dialogue)
    assert len(results) >= 1
    assert any("艾宾浩斯" in r["title"] for r in results)

def test_extract_bullet_points():
    dialogue = """学习技巧：
1. 主动回忆比被动复读更有效
2. 间隔重复巩固长期记忆
3. 费曼技巧帮助深度理解
4. 番茄工作法提升专注力"""
    results = extract_knowledge_from_dialogue(dialogue)
    assert any("要点" in r["title"] for r in results)

def test_extract_empty_dialogue():
    results = extract_knowledge_from_dialogue("今天天气真好。")
    assert results == []

def test_process_extraction_creates_files():
    dialogue = "元认知（Metacognition）是指对自己认知过程的认知和监控。"
    ids = process_extraction(dialogue)
    assert len(ids) >= 1
    # Verify file was created
    knowledge_dir = Path.home() / ".memory-system" / "knowledge"
    files = list(knowledge_dir.glob(f"{ids[0]}.md"))
    assert len(files) == 1
    content = files[0].read_text()
    assert "元认知" in content
