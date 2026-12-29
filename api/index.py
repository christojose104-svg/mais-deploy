"""Vercel Serverless Function entrypoint for EXAMORA."""
import sys
import traceback
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

try:
    from app import app  # noqa: E402, F401
except Exception:
    traceback.print_exc()
    raise
