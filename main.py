"""The Wi-Fi explains itself, in its own blinking voice."""

from pathlib import Path

LINE = (
    "I didn't drop you; my little light blinked, counted 47 devices and a "
    "microwave, heard the neighbour streaming through my wall, and chose peace."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
