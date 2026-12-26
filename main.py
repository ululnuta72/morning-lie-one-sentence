"""Writes one sentence: the small lie you tell yourself every morning."""

LINE = (
    "I'll clear my inbox before lunch, I tell myself over the first coffee, "
    "then spend the morning moving the same three emails to tomorrow like furniture."
)


def main():
    import os

    # Gate: one sentence, 1-240 characters.
    assert 1 <= len(LINE) <= 240
    assert LINE.endswith(".") and LINE.count(". ") == 0

    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
