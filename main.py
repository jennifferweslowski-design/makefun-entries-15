"""A dog's Yelp review of the human it lives with."""

from pathlib import Path

REVIEW = (
    "★★★★☆ Walkies 20 minutes late, dinner is the same brown crunchies, "
    "but floor service drops cheese and the bed is warm. Would beg again."
)


def main() -> None:
    assert len(REVIEW) <= 199, len(REVIEW)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
