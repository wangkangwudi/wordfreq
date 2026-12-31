"""Command-line entry point for the wordfreq tool."""

import argparse
import sys
from typing import List, Optional

from .stats import count_words, text_summary, tokenize, top_n


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="wordfreq",
        description="Count basic text statistics and the most frequent words.",
    )
    parser.add_argument("file", nargs="?", help="text file to read; read stdin when omitted")
    parser.add_argument(
        "-n",
        "--top",
        type=int,
        default=10,
        help="number of most frequent words to print (default: 10)",
    )
    return parser


def format_report(text: str, top: int) -> str:
    summary = text_summary(text)
    tokens = tokenize(text)
    counts = count_words(tokens)
    rows = top_n(counts, top)

    lines = [
        "=== Text summary ===",
        f"characters: {summary['characters']}",
        f"non-space characters: {summary['non_space_characters']}",
        f"words: {summary['words']}",
        f"unique words: {summary['unique_words']}",
        f"non-empty lines: {summary['lines']}",
        "",
        f"=== Top {len(rows)} words ===",
    ]
    if not rows:
        lines.append("(no words found)")
        return "\n".join(lines)

    width = max(len(word) for word, _ in rows)
    for rank, (word, freq) in enumerate(rows, start=1):
        lines.append(f"{rank:>2}. {word.ljust(width)}  {freq}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError as exc:
            print(f"wordfreq: cannot read file: {exc}", file=sys.stderr)
            return 1
    else:
        text = sys.stdin.read()

    print(format_report(text, args.top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
