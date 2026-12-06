import subprocess
import sys
from pathlib import Path

def test_cli_imports():
    """Verify cli module can be imported without errors."""
    cli_path = Path(__file__).parent.parent / "memory-system" / "cli.py"
    code = f"""
import sys
from pathlib import Path
__file__ = '{cli_path}'
exec(open('{cli_path}').read())
print('OK')
"""
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True, text=True, timeout=10
    )
    assert "OK" in result.stdout, f"stderr: {result.stderr}"

def test_process_extraction_in_cli_context():
    """Verify extraction works in the context of a multi-line dialogue."""
    # Add memory-system to path for imports
    sys.path.insert(0, str(Path(__file__).parent.parent / "memory-system"))
    from engine.extractor import extract_knowledge_from_dialogue
    dialogue = """用户: 我今天学到了分布式系统中的 CAP 定理
用户: CAP 定理（CAP Theorem）指的是分布式系统无法同时满足一致性、可用性和分区容错性"""
    results = extract_knowledge_from_dialogue(dialogue)
    assert len(results) >= 1
