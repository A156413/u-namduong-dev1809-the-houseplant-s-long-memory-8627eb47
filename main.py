#!/usr/bin/env python3
"""The Houseplant's Long Memory — one polite, cutting line.

Writes a single-line note from a neglected houseplant to the person
who forgot to water it, to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The gate allows 1 to 200 characters of UTF-8
text, not only white space; this program asserts that before and
after writing, and reads the file back to verify it.
"""

import os
import stat
from pathlib import Path

# Polite on the surface, cutting underneath: the plant graciously
# excuses its owner while its drooping leaves keep an exact,
# long-memoried account of the last watering.
NOTE = (
    "Please don't rush on my account — my leaves have drooped so "
    "long they've memorized the date you last remembered me: "
    "three Tuesdays ago."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def check_note(text: str) -> None:
    """Assert every gate limit on the note before it is written."""
    assert isinstance(text, str), "note must be text"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"note is {len(text)} characters, gate allows "
        f"{MIN_CHARS} to {MAX_CHARS}"
    )
    assert text.strip(), "note must not be only white space"
    assert "\n" not in text and "\r" not in text, "note must be one line"
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not silently at the gate.
    assert text.encode("utf-8").decode("utf-8") == text


def output_path() -> Path:
    """Resolve the output file from MAKEFUN_OUTPUT_DIR (default /output)."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / OUTPUT_NAME


def main() -> None:
    check_note(NOTE)

    path = output_path()
    path.write_text(NOTE, encoding="utf-8")
    os.chmod(path, 0o644)

    # Read back and re-verify exactly what the gate will see.
    written = path.read_text(encoding="utf-8")
    assert written == NOTE, "read-back differs from the intended note"
    check_note(written)
    mode = stat.S_IMODE(path.stat().st_mode)
    assert mode == 0o644, f"output mode is {oct(mode)}, expected 0o644"

    print(f"wrote {path} ({len(written)} characters, mode 0644)")


if __name__ == "__main__":
    main()
