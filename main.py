"""The honest restart-required popup, 40 unsaved tabs deep."""

from pathlib import Path

POPUP = (
    "Restart required to install updates. Your 40 unsaved tabs, the "
    "half-written email, and my respect for your timing will not be restored."
)


def main() -> None:
    assert len(POPUP) <= 199, len(POPUP)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(POPUP + "\n", encoding="utf-8")
    print(POPUP)


if __name__ == "__main__":
    main()
