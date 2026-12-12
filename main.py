"""Print the 3 a.m. refactor commit message and write it to /output/entry.txt."""

LINE = (
    "refactor: great news, 14 services now share one helper, so one typo "
    "in the greeting briefly renamed all 80,000 customers Greg on their receipts."
)


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
