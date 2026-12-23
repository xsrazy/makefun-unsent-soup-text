# SPDX-License-Identifier: MIT
"""Write the unsent text message entry to entry.txt.

The whole entry is one sentence: the text message its maker wishes
they had sent to someone and never did.
"""

import os
from pathlib import Path

LINE = "hey, i made too much soup again and for a second i forgot you don't live here anymore."


def main() -> None:
    if not 1 <= len(LINE) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    data = LINE.encode("utf-8")
    if not 1 <= len(data.decode("utf-8")) <= 240:
        raise ValueError("entry must be 1-240 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # Write exact bytes: UTF-8, no trailing newline.
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
