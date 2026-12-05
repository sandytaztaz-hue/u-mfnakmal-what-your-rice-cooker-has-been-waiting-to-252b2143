"""What Your Rice Cooker Has Been Waiting to Say.

Writes exactly one line to /output/entry.txt (UTF-8, 1-140 chars,
no trailing newline).
"""

import os

LINE = "You cook at seven, eat at midnight, and still expect me to keep it warm like five hours never happened."

MAX_CHARS = 140  # gate: /output/entry.txt is UTF-8 text of 1 to 140 chars


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, over the 140-char gate")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
