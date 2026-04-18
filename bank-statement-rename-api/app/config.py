from pathlib import Path
import os


BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INCOMING_DIR = BASE_DIR / "data" / "incoming"
DEFAULT_PROCESSED_DIR = BASE_DIR / "data" / "processed"

INCOMING_DIR = Path(os.getenv("STATEMENT_INPUT_DIR", str(DEFAULT_INCOMING_DIR))).resolve()
PROCESSED_DIR = Path(os.getenv("STATEMENT_OUTPUT_DIR", str(DEFAULT_PROCESSED_DIR))).resolve()
ALLOWED_ROOTS = [INCOMING_DIR, PROCESSED_DIR]
