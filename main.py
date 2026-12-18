"""Your pillow texts you at midnight."""

ENTRY = (
    "You've flipped me 14 times tonight. At this point "
    "I'm not a pillow, I'm a pancake with feelings."
)


CHAR_LIMIT = 140


def validate(entry: str) -> str:
    if len(entry) > CHAR_LIMIT:
        raise SystemExit(f"text too long: {len(entry)}/{CHAR_LIMIT} chars")
    if not entry.endswith("."):
        raise SystemExit("must finish with a period")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
