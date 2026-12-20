"""Write what the fridge grumbles at 2 AM."""

from pathlib import Path

LINE = (
    "I hum all night keeping your secrets cold, and you still open me "
    "at 2 AM like I'm hiding a better life in here."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty rules: one trimmed English line, 1-139 chars."""
    assert line == line.strip() and line, "line must be non-empty and trimmed"
    assert 1 <= len(line) <= 139, "line must be 1-139 characters"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.isascii(), "line must be plain English text"


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Round-trip check: what landed on disk must be exactly the entry.
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "written entry does not match the line"
    validate(written)

    print(LINE)


if __name__ == "__main__":
    main()
