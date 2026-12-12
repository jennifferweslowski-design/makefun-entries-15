"""Three cheap ingredients that taste like a tasting menu."""

from pathlib import Path

RECIPE = (
    "Eggs, stale bread, one lemon: crisp the bread in browned butter, "
    "soft-scramble the eggs, lemon over everything — bistro brunch, 40 cents."
)


def main() -> None:
    assert len(RECIPE) <= 160, len(RECIPE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
