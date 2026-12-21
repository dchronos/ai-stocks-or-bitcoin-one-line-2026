import os
from pathlib import Path

LINE = (
    "Bitcoin wins: AI stocks are priced for flawless execution, "
    "while Bitcoin is priced for a world losing faith in flawless institutions."
)


def build_entry_text() -> str:
    return LINE


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
