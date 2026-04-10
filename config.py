# config.py  ← place at project root

from pathlib import Path

# ─────────────────────────────
# ROOT DIRECTORY
# ─────────────────────────────
ROOT_DIR = Path(__file__).resolve().parent

# ─────────────────────────────
# PATHS
# ─────────────────────────────
DB_PATH = ROOT_DIR / "data" / "db" / "database.db"
VECTOR_DB_PATH = ROOT_DIR / "vector_db"
POLICIES_PATH = ROOT_DIR / "data" / "policies"
LOGS_PATH = ROOT_DIR / "data" / "logs" / "complaints.json"
