"""
Utility script to remove team images referenced by the old landing page.
Run from the repository root or from the `core` directory with the active venv.

Usage (PowerShell):
    python .\core\scripts\remove_team_images.py

This script will safely remove files if they exist and print what it did.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # points to core/
FILES = [
    ROOT / "public" / "static" / "img" / "team" / "team-2.JPG",
    ROOT / "public" / "static" / "img" / "team" / "team-3.jpg",
    ROOT / "public" / "static" / "img" / "team" / "team-4.jpg",
]

def main():
    removed = []
    for p in FILES:
        try:
            if p.exists():
                p.unlink()
                removed.append(str(p))
        except Exception as e:
            print(f"Failed to remove {p}: {e}")
    if removed:
        print("Removed files:")
        for r in removed:
            print(" -", r)
    else:
        print("No team images found to remove (they may already be deleted).")

if __name__ == '__main__':
    main()
