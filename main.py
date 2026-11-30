#!/usr/bin/env python3
"""Fortune in One Breath — writes one line of fortune-cookie wisdom.

The fortune is chosen at build time from ten scored candidates and
embedded here as a constant. The program validates it against the
competition gate (UTF-8 text, 1-80 characters, a single non-whitespace
line), writes it to /output/entry.txt with no trailing newline, then
re-reads the file and verifies the bytes match, decodes the stored bytes
back to UTF-8, and re-checks the decoded text against the gate.
Standard library only. The output directory itself is never removed;
only the entry file inside it is written.
"""

import os
import sys

# The fortune, chosen at build time from ten candidates scored against
# the published judge brief, in its stated order:
#   1. a single-sentence fortune cookie for a human living in 2026;
#   2. wise — an insight that still holds a week later;
#   3. memorable — a rhythm, image or turn that stays after one reading;
#   4. speaks to a 2026 life of screens, speed and uncertainty, in words
#      that will still read true years later;
#   5. generous counsel, not a scolding or a slogan.
# Winner (71 chars): "refresh" is the 2026 habit (the feed, the inbox);
# "will not love you back" is the turn that reframes the reader's day;
# "water what is already growing" is the generous counsel, a concrete
# image that needs no explaining. No cliche, no instruction to the
# reader, no gimmick — the wisdom is inside the image itself.
FORTUNE = "What you refresh will not love you back; water what is already growing."


def main() -> int:
    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    line = FORTUNE

    # Gate validation, inside the program: fail loudly, write nothing.
    if not line or not line.strip():
        print("error: fortune is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: fortune must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 80:
        print(
            "error: fortune is %d characters, outside the 1-80 range"
            % len(line),
            file=sys.stderr,
        )
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("error: fortune must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Verify what was written: byte-for-byte match, then decode the stored
    # bytes back to UTF-8 and re-check the decoded text against the gate.
    # The competition counts characters, not bytes, so a file that stored
    # fine as bytes but decodes differently must fail here, not at the
    # judge.
    with open(path, "rb") as f:
        stored = f.read()
    if stored != data:
        print("error: entry.txt does not match the fortune", file=sys.stderr)
        return 1
    try:
        decoded = stored.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("error: entry.txt is not valid UTF-8: %s" % exc, file=sys.stderr)
        return 1
    if decoded != line:
        print("error: decoded entry.txt differs from the fortune", file=sys.stderr)
        return 1
    if not 1 <= len(decoded) <= 80:
        print(
            "error: decoded entry.txt is %d characters, outside the 1-80 range"
            % len(decoded),
            file=sys.stderr,
        )
        return 1
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
