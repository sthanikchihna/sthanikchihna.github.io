"""Reads the species files. Shared by check_species.py and make_qr.py."""
import pathlib
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = ROOT / "content" / "species"


def read(path):
    parts = path.read_text(encoding="utf-8").lstrip("\ufeff").split("---", 2)
    return (yaml.safe_load(parts[1]) if len(parts) > 2 else None) or {}


def load():
    """English pages only, as (page name, fields)."""
    return [(p.stem, read(p)) for p in sorted(FOLDER.glob("*.md"))
            if not p.name.startswith("_") and "." not in p.stem]


def published(data):
    return not data.get("draft")
