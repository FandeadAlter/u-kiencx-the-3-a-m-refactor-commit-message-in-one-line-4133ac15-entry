"""Print the 3 a.m. refactor commit message and write it to /output/entry.txt."""

LINE = (
    "refactor: great news, 14 services now share one helper, so one typo "
    "in the greeting briefly renamed all 80,000 customers Greg on their receipts."
)


def main() -> None:
    # One-line commit message guard: keep it short enough to scan at a glance.
    assert len(LINE) <= 160, "commit message must stay within 160 characters"
    assert len(LINE.split()) <= 25, "commit message must stay within 25 words"
    assert LINE.count(".") >= 1, "commit message needs a complete sentence"
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
