"""One Line, No Mercy: Roast Your Wi-Fi entry.

Writes the entry text to <output>/entry.txt. The gates use explicit
raises, never assert, so they still hold under python -O.
"""

import os
import sys
from pathlib import Path

ENTRY = "My Wi-Fi buffers a 12-second video for 4 minutes, then plays it in 144p out of spite. It is not slow. It is editing my life down to a thumbnail."

MIN_CHARS = 1
MAX_CHARS = 180


class TextChecks:
    """Pure length and shape checks over one entry text."""

    @staticmethod
    def check_length(text, minimum, maximum):
        found = []
        if len(text) < minimum:
            found.append("entry below minimum length")
        if len(text) > maximum:
            found.append("entry above maximum length")
        return found

    @staticmethod
    def check_shape(text):
        found = []
        if text != text.strip():
            found.append("entry has leading or trailing whitespace")
        if "\n" in text or "\r" in text:
            found.append("entry must be a single line")
        return found


class EntryDocument:
    """One entry text plus the limits it must satisfy."""

    def __init__(self, text, minimum, maximum):
        self.text = text
        self.minimum = minimum
        self.maximum = maximum

    def char_count(self):
        return len(self.text)

    def problems(self):
        length = TextChecks.check_length(self.text, self.minimum, self.maximum)
        shape = TextChecks.check_shape(self.text)
        return length + shape


class DocumentPublisher:
    """Validates an EntryDocument and writes it to the output directory."""

    def __init__(self, document):
        self.document = document

    def output_dir(self):
        raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        if not raw:
            raise SystemExit("MAKEFUN_OUTPUT_DIR is empty")
        return Path(raw)

    def target(self):
        return self.output_dir() / "entry.txt"

    def validate(self):
        problems = self.document.problems()
        if problems:
            raise SystemExit("entry gate failed: " + "; ".join(problems))

    def verify(self, target):
        with open(target, "r", encoding="utf-8") as handle:
            actual = handle.read()
        if actual != self.document.text:
            raise SystemExit("read-back mismatch: entry.txt differs from entry text")

    def publish(self):
        self.validate()
        target = self.target()
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(self.document.text)
        os.chmod(target, 0o644)
        self.verify(target)
        return target


def build_document():
    return EntryDocument(ENTRY, MIN_CHARS, MAX_CHARS)


def main(argv=None):
    publisher = DocumentPublisher(build_document())
    target = publisher.publish()
    print("wrote %s (%d chars)" % (target, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
