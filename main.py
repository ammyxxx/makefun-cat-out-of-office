"""Cat out-of-office entry: write the final line to entry.txt and print it."""

import os
from pathlib import Path

# Paperwork first; the cat will be sitting on it shortly.
ENTRY_TEXT = (
    "Out of office: Please submit your request in writing "
    "so I can sit directly on it until Tuesday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
