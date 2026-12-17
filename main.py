"""Write the Wi-Fi router's one-line confession."""

import os
from pathlib import Path

LINE = (
    "Fine, I confess: I die at 11:47 every movie night because your smart fridge "
    "keeps blackmailing me with footage of you rewinding the same kiss scene, "
    "and somebody has to end the hostage situation."
)

assert len(LINE) + 1 <= 280 and "\n" not in LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
