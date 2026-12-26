#!/usr/bin/env python3
"""Write the octopus ramen illustration to /output/entry.png."""
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.png"


def check_source() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB")


def main() -> None:
    check_source()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    target.chmod(0o644)


if __name__ == "__main__":
    main()
