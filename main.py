"""The excuse right after 'it works on my machine'."""

from pathlib import Path

EXCUSE = (
    "It works on my machine — where the clock is wrong, the cache is from "
    "March, and one undocumented env var quietly does all the real work."
)


def main() -> None:
    assert len(EXCUSE) <= 200, len(EXCUSE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
