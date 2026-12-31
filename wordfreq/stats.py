"""Text statistics and word-frequency helpers for the wordfreq CLI.

The module depends only on the Python standard library so that the tool
can run without installing any third-party packages.
"""

from collections import Counter
from typing import Dict, List, Tuple
import re

_WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['\-][A-Za-z0-9]+)*")


def tokenize(text: str) -> List[str]:
    """Split text into lower-case word tokens.

    Tokens are sequences of letters and digits, optionally containing an
    apostrophe or a hyphen in the middle. Punctuation and surrounding
    whitespace are ignored.
    """
    return [match.group(0).lower() for match in _WORD_RE.finditer(text)]


def count_words(tokens: List[str]) -> Dict[str, int]:
    """Count occurrences of each token, returning a plain dict."""
    return dict(Counter(tokens))


def text_summary(text: str) -> Dict[str, int]:
    """Compute basic length statistics for the given text.

    Keys:
        characters: total characters including whitespace and punctuation
        non_space_characters: characters excluding whitespace
        words: number of word tokens
        unique_words: number of distinct word tokens
        lines: number of non-empty lines
    """
    tokens = tokenize(text)
    non_space = sum(1 for ch in text if not ch.isspace())
    lines = [line for line in text.splitlines() if line.strip()]
    return {
        "characters": len(text),
        "non_space_characters": non_space,
        "words": len(tokens),
        "unique_words": len(set(tokens)),
        "lines": len(lines),
    }


def top_n(counts: Dict[str, int], n: int) -> List[Tuple[str, int]]:
    """Return the top ``n`` words by frequency.

    Ties are broken alphabetically so the result is deterministic.
    """
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ordered[:n]
