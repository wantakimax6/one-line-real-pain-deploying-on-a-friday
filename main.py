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
    """Return the line unchanged, or raise if it breaks the gate rules.

    The gate is strict on purpose: exactly one physical line, no
    leading/trailing whitespace, no tabs or other control characters,
    at most MAX_CHARS characters, and a clean UTF-8 round-trip so the
    bytes on disk decode back to precisely this string.
    """
    if not isinstance(text, str):
        raise TypeError("entry line must be a string")
    if not text.strip():
        raise ValueError("entry line must not be blank")
    if text != text.strip():
        raise ValueError("entry line must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 round-trip")
    return text


def output_path() -> str:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; otherwise the
    competition rules name /output/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        # Resolve relative to an absolute path so the result does not
        # depend on the caller's working directory after this point.
        return os.path.join(os.path.abspath(os.path.expanduser(out_dir)), "entry.txt")
    return "/output/entry.txt"


def write_and_verify(path: str, line: str) -> None:
    """Write ``line`` plus one newline, then prove the bytes on disk.

    The file is read back in binary mode and compared byte-for-byte
    with the expected UTF-8 payload, so a truncated write, a stray
    BOM, or a newline translation can never pass silently.
    """
    expected = (line + "\n").encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(expected)
        fh.flush()
        os.fsync(fh.fileno())
    with open(path, "rb") as fh:
        actual = fh.read()
    if actual != expected:
        raise OSError(
            f"read-back mismatch for {path}: "
            f"expected {len(expected)} bytes, found {len(actual)}"
        )
    # The decoded payload must still satisfy every gate rule.
    validate(actual.decode("utf-8").removesuffix("\n"))


def main() -> None:
    line = validate(LINE)
    path = output_path()
    write_and_verify(path, line)
    print(line)


if __name__ == "__main__":
    try:
        main()
    except (OSError, TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
