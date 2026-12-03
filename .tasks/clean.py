#!/usr/bin/env python3
"""Remove __pycache__ directories from the project tree."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {".git", ".venv", "dist", ".mypy_cache", ".pytest_cache"}


def main() -> None:
    for path in ROOT.rglob("__pycache__"):
        if SKIP_PARTS.intersection(path.parts):
            continue
        shutil.rmtree(path)


if __name__ == "__main__":
    main()
