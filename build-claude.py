#!/usr/bin/env python3
"""Copy the shared public files into the standalone Claude package."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "plugins/one-small-forge"
SHARED = ("LICENSE", "BRAND.md", "skills/one-small-forge-cad/SKILL.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the existing package copies")
    args = parser.parse_args()
    for path in SHARED:
        data = (ROOT / path).read_bytes()
        target = PACKAGE / path
        if args.check:
            if not target.is_file() or target.read_bytes() != data:
                parser.error(f"rebuild the package to update {path}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)


if __name__ == "__main__":
    main()
