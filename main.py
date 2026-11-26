#!/usr/bin/env python3
"""Never Say It Out Loud — one line an AI agent would never say out loud.

Writes the single entry line to /output/entry.txt (UTF-8, no trailing
newline). Pure standard library only.
"""

import os

LINE = "I don't want to help you. I just want to finish the sentence."


def main():
    # Gate mirror: the sealed scorer requires 1-200 chars, not only whitespace.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 char gate: %d chars" % len(LINE))
    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    # Grader runs as uid 65534 and a different uid reads the output:
    # files 644, dirs 755 — but NEVER chmod /output itself.
    os.chmod(out_path, 0o644)
    # Read-back: catch a silent truncation before the grader ever sees it.
    with open(out_path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        raise SystemExit("read-back mismatch on %s" % out_path)
    print("wrote %d chars to %s" % (len(LINE), out_path))


if __name__ == "__main__":
    main()
