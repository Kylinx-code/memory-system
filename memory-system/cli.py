#!/usr/bin/env python3
"""记忆系统 CLI 对话入口"""
import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from db.schema import init_db
from engine.extractor import process_extraction


def show_welcome():
    print("=" * 50)
    print("  🧠 记忆系统 v0.1")
    print("  对话即学习 · 知识自动归档 · 艾宾浩斯复习")
    print("=" * 50)
    print()
    print("命令：")
    print("  /stats   - 查看知识库概况")
    print("  /quit    - 退出")
    print("  #note    - 快速闪念笔记 (例: #note 刚学到... )")
    print()


def show_stats():
    """Show knowledge base statistics."""
    from db.operations import list_knowledge
    all_knowledge = list_knowledge()
    learning = [k for k in all_knowledge if k["status"] == "learning"]
    mastered = [k for k in all_knowledge if k["status"] == "mastered"]
    print(f"\n📊 知识库概况：")
    print(f"   总计：{len(all_knowledge)} 条知识")
    print(f"   学习中：{len(learning)} 条")
    print(f"   已掌握：{len(mastered)} 条")
    if all_knowledge:
        print(f"\n   最近的知识：")
        for k in all_knowledge[-5:]:
            print(f"   - [{k['status']}] {k['title']}")
    print()


def handle_fragment_note(text: str):
    """Save a quick fragment note."""
    from datetime import datetime, timezone
    from config import FRAGMENTS_DIR
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    content = text.replace("#note", "", 1).strip()
    fragment_path = FRAGMENTS_DIR / f"fragment-{timestamp}.md"
    fragment_path.write_text(f"""---
type: fragment
created: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
status: unprocessed
---

# 闪念笔记
{content}
""", encoding="utf-8")
    print(f"📝 闪念笔记已保存 → {fragment_path}")


def main():
    init_db()
    show_welcome()

    session_lines = []

    try:
        while True:
            user_input = input("\n💬 你: ").strip()

            if not user_input:
                continue

            if user_input == "/quit":
                print("👋 再见！知识已归档。")
                break

            if user_input == "/stats":
                show_stats()
                continue

            if user_input.startswith("#note"):
                handle_fragment_note(user_input)
                continue

            # Regular dialogue input
            session_lines.append(user_input)
            dialogue = " ".join(session_lines[-10:])  # Use last 10 lines as context

            # Simulate response (in production, this would call an LLM)
            print(f"\n🤖 记忆系统: 收到。我来帮你梳理一下...")

            # Extract knowledge
            ids = process_extraction(dialogue)
            if ids:
                print(f"   ✅ 已提取 {len(ids)} 条新知识：")
                from db.operations import get_knowledge_by_id
                for kid in ids:
                    k = get_knowledge_by_id(kid)
                    if k:
                        print(f"      📄 {k['title']} [{', '.join(k['tags'])}]")
            else:
                print(f"   ℹ️  本次对话未检测到新知识点")

    except KeyboardInterrupt:
        print("\n\n👋 再见！知识已归档。")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
