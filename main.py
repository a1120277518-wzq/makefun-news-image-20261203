#!/usr/bin/env python3
"""Copy the bundled entry image to the required output path.

No network access. Deterministic: the output is a byte-for-byte copy
of entry.png next to this file.
Set MAKEFUN_OUTPUT_PATH to override the destination for local testing.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled image missing: {source}")
    with source.open("rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("bundled image is not a PNG")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
