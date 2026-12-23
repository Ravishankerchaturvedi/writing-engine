"""Command-line interface for writing-engine."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import draft_from_example, draft_from_files


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="writing-engine",
        description="Draft source-aware copy from a research brief and voice JSON file.",
    )
    parser.add_argument("brief", nargs="?", help="path to a research-brief JSON file")
    parser.add_argument("voice", nargs="?", help="path to a voice JSON file (omit for a bundled fixture)")
    parser.add_argument("--version", action="version", version=f"writing-engine {__version__}")
    parser.add_argument("--json", action="store_true", help="print one JSON object")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.brief:
        parser.error("brief is required")
    try:
        result = draft_from_files(args.brief, args.voice) if args.voice else draft_from_example(args.brief)
    except ValueError as exc:
        print(f"writing-engine: error: {exc}", file=sys.stderr)
        return 64
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"voice: {result['voice']}")
        print(f"sources: {len(result['sources'])}")
        print(result["draft"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
