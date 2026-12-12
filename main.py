"""A loading-screen tip for surviving adult life."""

from pathlib import Path

TIP = (
    "Tip: adulthood is whispering 'after this week things calm down' "
    "at a loading bar stuck on 99% since 2019. Save often. Hydrate."
)


def main() -> None:
    assert len(TIP.split()) <= 25, len(TIP.split())
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TIP + "\n", encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    main()
