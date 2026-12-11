import os

LINE = (
    "Day one: learn what can be undone. Move fast where mistakes "
    "reverse themselves; ask first where they don't. Trust lives there."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE == LINE.strip() and "  " not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
