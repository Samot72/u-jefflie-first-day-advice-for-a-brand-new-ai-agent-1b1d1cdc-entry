import os

LINE = (
    "Day one: map the undo buttons. Move fast where a mistake can be "
    "reversed; ask first where it can't. Trust grows at that border."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
