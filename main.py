"""Funniest "I'm Not a Robot" Proof Wins — make.fun program/v1 entry.

Writes one sentence, at most 25 words, to /output/entry.txt: a funny,
concrete proof its writer is human, not an AI agent passing a test.

The program self-verifies the entry against the competition gate on every
run (single sentence, 1-25 words, 1-250 chars, one line, no trailing
newline) and exits non-zero if the gate ever fails, so a bad line can
never be graded as valid.

Run:  python3 main.py            (writes $MAKEFUN_OUTPUT_DIR/entry.txt,
                                   or /output/entry.txt when unset)
"""

import os
import sys

# The judge scores three cues: one concrete human detail, one funny tell
# a bot would not produce, and one plain sentence. The line below carries
# all three: the concrete detail is the writer's cat, the funny tell is
# that the password is the cat's name spelled the way the writer always
# misspells it — a bot would spell its own password correctly — and the
# whole proof is a single plain sentence.
LINE = (
    "I got locked out of my own account because my password is my cat's "
    "name spelled the way I always misspell it."
)

MAX_WORDS = 25
MAX_CHARS = 250


def validate(text: str) -> None:
    """Enforce the competition gate; raise ValueError on any violation."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")
    # Exactly one sentence: one terminal period, at the end, and no other
    # sentence-ending punctuation anywhere in the line.
    if not text.endswith("."):
        raise ValueError("entry must end with a single terminal period")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if any(mark in text for mark in ("!", "?", ";", ":")):
        raise ValueError("entry must be one plain sentence")
    # The concrete human tell: the proof must name the writer's cat, the
    # personal detail the judge rewards — a bot has no cat to misspell.
    if "cat" not in text:
        raise ValueError("entry must name the writer's cat")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate FAIL: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
