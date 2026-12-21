import os
from pathlib import Path

LINE = (
    "Bitcoin wins: AI stocks are priced for flawless execution, "
    "while Bitcoin is priced for a world losing faith in flawless institutions."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
