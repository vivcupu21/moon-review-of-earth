"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the Moon's voice to
entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR
(default /output), as the program/v1 harness expects.
"""

import os

LINE = (
    "Verdict: you never set in my sky, Earth; you wax as I wane, "
    "blue and blinking with lights — four billion years, "
    "and I'm the fickle one."
)


def check(line):
    """Mirror the sealed gate: one UTF-8 line of 1..140 characters."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1..140")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (line + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
