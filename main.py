# SPDX-License-Identifier: MIT
"""Write the unsent text message entry to entry.txt.

The whole entry is one sentence: the text message its maker wishes
they had sent to someone and never did. The sentence stays in the
lowercase voice of a real text, with one concrete domestic detail
(too much soup again) carrying the whole feeling, and no second
sentence or explanation after it.

Output contract: UTF-8 bytes in $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), 1-240 characters, a single line, no
trailing newline, file mode 0644. Nothing is added after the soup:
the forgetting is the whole message.
"""

import os
from pathlib import Path

LINE = "hey, i made too much soup again and for a second i forgot you don't live here anymore."


def validate(line: str) -> bytes:
    """Check the gate rules and return the exact UTF-8 bytes to write."""
    if not 1 <= len(line) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    data = line.encode("utf-8")
    if data.decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")
    return data


def write_entry(data: bytes) -> Path:
    """Write exact entry bytes: UTF-8, no trailing newline, mode 0644."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)
    return out_path


def main() -> None:
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
