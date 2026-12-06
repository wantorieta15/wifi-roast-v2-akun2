# SPDX-License-Identifier: MIT
"""One Line, No Mercy: Roast Your Wi-Fi (Account 2, v2).

Writes one line to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default
``/output``): my Wi-Fi buffers a 12-second video for 4 minutes, then
plays it in 144p out of spite. It is not slow -- it is editing my
life down to a thumbnail. The roast is a precise, recognisable
betrayal with a surprise turn (spiteful video editing) and the punch
in the final clause.

Judge (z-ai/glm-5.3-flash, pairwise) weighs first roasting the
entrant's Wi-Fi and its betrayals, then a precise sting the reader
winces at before laughing, then a surprise angle, then a rhythm that
fits one breath, then repeatability. v1 (bathroom corner, 11 drops
in one Zoom call) scored 445,219 (rank 1,147/1,613); v2 uses a new
buffering angle instead of the dead-zone trope. This account's scene
differs from Account 1's.

Gate (from the kit): entry.txt must be UTF-8 text of 1 to 180
characters, not whitespace-only, a single line.
"""

from __future__ import annotations

import os
from pathlib import Path

_LIMIT = 180

# Three short sentences: the complaint, the denial, the punch.
_FRAGMENTS = [
    "My Wi-Fi buffers a 12-second video for 4 minutes, then plays it in 144p out of spite.",
    "It is not slow.",
    "It is editing my life down to a thumbnail.",
]


def _assemble(fragments: list[str]) -> str:
    # One space between fragments; no trailing newline in the entry.
    return " ".join(fragment for fragment in fragments if fragment)


def _check(text: str) -> list[str]:
    problems: list[str] = []
    if "\n" in text or "\r" in text:
        problems.append("must be a single line")
    if len(text) < 1 or len(text) > _LIMIT:
        problems.append(f"length {len(text)} not in 1-{_LIMIT}")
    if not text.strip():
        problems.append("must not be whitespace-only")
    if text.strip() != text:
        problems.append("must not have surrounding whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be UTF-8 encodable")
    return problems


def _output_path() -> Path:
    directory = os.getenv("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    return Path(directory) / "entry.txt"


def write_entry(entry: str, destination: Path) -> None:
    # Direct write (no atomic rename) + explicit mode, then read back
    # and verify the bytes on disk are exactly the gated entry.
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    os.chmod(destination, 0o644)
    if destination.read_text(encoding="utf-8") != entry:
        raise SystemExit("read-back mismatch: entry.txt differs from entry")


def main() -> None:
    entry = _assemble(_FRAGMENTS)
    problems = _check(entry)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    destination = _output_path()
    write_entry(entry, destination)
    print(f"wrote {destination} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
