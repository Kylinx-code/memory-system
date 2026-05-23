import os
from pathlib import Path

BASE_DIR = Path(os.environ.get("MEMORY_HOME", Path.home() / ".memory-system"))
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
FRAGMENTS_DIR = BASE_DIR / "fragments"
PROFILE_DIR = BASE_DIR / "profile"
DB_PATH = BASE_DIR / "memory.db"
CHROMA_PATH = BASE_DIR / "chroma_db"

# Ensure directories exist
for d in [KNOWLEDGE_DIR, FRAGMENTS_DIR, PROFILE_DIR, CHROMA_PATH]:
    d.mkdir(parents=True, exist_ok=True)
