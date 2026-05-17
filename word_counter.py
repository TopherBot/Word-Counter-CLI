#!/usr/bin/env python3
"""word_counter.py - A tiny CLI utility to count lines, words, and characters.

Designed with readability, clean structure, and robust logging in mind.
"""

import argparse
import logging
import sys
from pathlib import Path

# -----------------------------------------------------------------------------
# Logging configuration
# -----------------------------------------------------------------------------

def configure_logging(debug: bool = False) -> None:
    """Configure the root logger.

    Args:
        debug (bool): If True, set log level to DEBUG; otherwise INFO.
    """
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

# -----------------------------------------------------------------------------
# Core functionality
# -----------------------------------------------------------------------------

def count_file(path: Path) -> dict:
    """Count lines, words, and characters in the given file.

    Args:
        path (Path): Path to the text file.

    Returns:
        dict: Mapping with keys ``lines``, ``words``, and ``characters``.
    """
    logging.debug("Opening file %s", path)
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        logging.error("File %s is not UTF-8 encoded.", path)
        raise
    except Exception as exc:
        logging.error("Failed to read file %s: %s", path, exc)
        raise

    lines = content.splitlines()
    words = content.split()
    characters = len(content)

    logging.debug("Lines counted: %d", len(lines))
    logging.debug("Words counted: %d", len(words))
    logging.debug("Characters counted: %d", characters)

    return {
        "lines": len(lines),
        "words": len(words),
        "characters": characters,
    }

# -----------------------------------------------------------------------------
# CLI handling
# -----------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Count lines, words, and characters in a text file.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "filepath",
        type=Path,
        help="Path to the text file to be analysed.",
    )
    parser.add_argument(
        "-d",
        "--debug",
        action="store_true",
        help="Enable debug‑level logging.",
    )
    return parser

def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    configure_logging(debug=args.debug)
    logging.info("Starting word count for %s", args.filepath)

    if not args.filepath.is_file():
        logging.error("File not found: %s", args.filepath)
        sys.exit(1)

    try:
        stats = count_file(args.filepath)
    except Exception:
        logging.exception("An unexpected error occurred while processing the file.")
        sys.exit(2)

    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Characters: {stats['characters']}")

if __name__ == "__main__":
    main()
