#!/usr/bin/env python3
"""Create the static site bundle published by Netlify."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "dist"

EXCLUDED_DIRECTORIES = {
    ".git",
    ".netlify",
    "dist",
    "netlify",
    "node_modules",
    "source",
    "tools",
}

EXCLUDED_FILES = {
    ".gitignore",
    ".DS_Store",
    "DEPLOY.md",
    "MEASUREMENTS.md",
    "README.md",
    "netlify.toml",
    "package-lock.json",
    "package.json",
    "serve.py",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--no-admin",
        action="store_true",
        help="exclude admin.html from the published site",
    )
    return parser.parse_args()


def should_exclude(path: Path, no_admin: bool) -> bool:
    if path.name.startswith("."):
        return True
    if path.name in EXCLUDED_DIRECTORIES or path.name in EXCLUDED_FILES:
        return True
    if no_admin and path.name == "admin.html":
        return True
    return path.name == "__pycache__" or path.suffix in {".pyc", ".psd"}


def copy_entry(source: Path, destination: Path, no_admin: bool) -> None:
    if source.is_dir():
        shutil.copytree(
            source,
            destination,
            ignore=lambda directory, names: [
                name
                for name in names
                if should_exclude(Path(directory) / name, no_admin)
            ],
        )
        return

    shutil.copy2(source, destination)


def build(no_admin: bool) -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()

    for source in sorted(ROOT.iterdir()):
        if should_exclude(source, no_admin):
            continue
        copy_entry(source, OUTPUT / source.name, no_admin)

    files = sum(1 for path in OUTPUT.rglob("*") if path.is_file())
    size = sum(path.stat().st_size for path in OUTPUT.rglob("*") if path.is_file())
    print(f"Built {files} files in {OUTPUT} ({size / 1024 / 1024:.1f} MB)")


if __name__ == "__main__":
    build(parse_args().no_admin)
