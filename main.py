"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (max 140 characters) to the
entry output file the make.fun grader reads.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Deploying on Friday is microwaving fish in the shared kitchen "
    "at 4:59 and leaving \u2014 nobody stops you, but everyone "
    "smells it till Monday."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not text.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def output_path() -> str:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; otherwise the
    competition rules name /output/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
