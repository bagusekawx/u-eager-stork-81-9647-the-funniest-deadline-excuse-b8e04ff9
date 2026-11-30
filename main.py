"""Funniest Deadline Excuse entry: emits the one-liner into entry.txt."""

import os
from pathlib import Path

EXCUSE = "I swear I finished it, but autocorrect turned every 'public' into 'pubic', so I spent the night proofreading 30 pages."


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def emit_entry(target_dir: Path) -> Path:
    # The gate reads exactly one file, so the write stays a single shot.
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.txt"
    destination.write_text(EXCUSE, encoding="utf-8")
    return destination


if __name__ == "__main__":
    emit_entry(resolve_output_dir())
