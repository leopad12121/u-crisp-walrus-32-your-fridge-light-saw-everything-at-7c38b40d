"""Your Fridge Light Saw Everything at 3 A.M. — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "3:07 a.m. — last slice of his sister's birthday cheesecake, whispering 'just evening it out.' Tomorrow he'll blame the dog, asleep and lactose-intolerant."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
