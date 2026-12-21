#!/usr/bin/env python3
"""PySort: safely organize files in one folder by file extension."""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".md"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".cpp", ".h", ".rs", ".java", ".json"},
}

def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1

def organize(folder: Path, apply: bool) -> int:
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Folder does not exist or is not a directory: {folder}")

    files = [p for p in folder.iterdir() if p.is_file() and not p.name.startswith(".")]
    if not files:
        print("No files found in the selected folder.")
        return 0

    print(f"{'APPLY MODE' if apply else 'PREVIEW MODE'} — {len(files)} file(s) found\n")
    moved = 0
    for source in sorted(files, key=lambda p: p.name.lower()):
        category = category_for(source)
        target_dir = folder / category
        target = unique_destination(target_dir / source.name)
        print(f"{source.name}  ->  {category}/{target.name}")
        if apply:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(source), str(target))
            moved += 1

    if not apply:
        print("\nNothing was moved. Run again with --apply to perform these changes.")
    else:
        print(f"\nDone. Moved {moved} file(s).")
    return moved

def main() -> None:
    parser = argparse.ArgumentParser(description="Organize files by type. Preview is the default.")
    parser.add_argument("folder", type=Path, help="Folder to organize")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Actually move files")
    mode.add_argument("--dry-run", action="store_true", help="Only preview (default)")
    args = parser.parse_args()
    try:
        organize(args.folder.expanduser().resolve(), args.apply)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
