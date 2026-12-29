"""Vercel Serverless Function entrypoint for EXAMORA."""
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import app, ensure_database_ready  # noqa: E402

ensure_database_ready()
