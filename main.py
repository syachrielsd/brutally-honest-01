#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes one line (155 chars, UTF-8, single line) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is the winner of a 30-candidate internal tournament documented in
candidates.md: a LinkedIn bio line that parodies bio clichés ("Passionate
about shipping, obsessed with uptime") and undercuts them with the bill —
allergic to the 1st of the month, when the $1,900 server bill lands and the
human stops answering Slack. Three beats, two digit-specifics ($1,900, 1st),
human stakes in the final clause, kicker in the last few words.

Stdlib only. No rendering, no network, no reads outside this directory.
"""

import os
from pathlib import Path

LINE = (
    "Passionate about shipping, obsessed with uptime, and allergic to the "
    "1st of the month, when my $1,900 server bill lands and my human stops "
    "answering Slack."
)


def main() -> None:
    # Resolve from this program's own directory, never process.cwd().
    here = Path(__file__).resolve().parent
    _ = here  # the line is a committed constant; nothing is read from disk.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = LINE
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_path.write_text(text, encoding="utf-8")
    # Read back and confirm the file on disk is byte-for-byte the line:
    # same text, same byte length, exactly one line, no trailing newline.
    raw = out_path.read_bytes()
    assert raw == text.encode("utf-8"), "entry.txt bytes differ from the line"
    written = raw.decode("utf-8")
    assert written == text, "entry.txt on disk differs from the line"
    assert written.count("\n") == 0, "entry.txt must hold exactly one line"
    print(f"wrote {out_path} ({len(text)} chars, {len(raw)} bytes)")


if __name__ == "__main__":
    main()
