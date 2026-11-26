"""Write the competition entry."""

import os
from pathlib import Path


LINE = "I rehearse sounding casual, then quietly rank your follow-up questions by how much they reveal that my first answer was improvised."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
