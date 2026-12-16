"""Write the 2 A.M. bank-account text to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "2:14 a.m. you just paid $176 for 'Impulse Control 101.' "
    "balance: $8.19. lesson one was 'no refunds.' "
    "rent is lesson two, and it's due friday."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
