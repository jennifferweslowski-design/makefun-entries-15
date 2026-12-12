"""Last words of a laptop at 1% battery."""

from pathlib import Path

LINE = "Tell my charger... I waited by the door. I always waited."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
