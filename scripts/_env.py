"""Tiny .env loader — no dependencies.
Looks for a .env file at the repo root and populates os.environ from it."""
import os, pathlib

def load():
    p = pathlib.Path(__file__).parent.parent / ".env"
    if not p.exists():
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        os.environ.setdefault(k, v)

load()
