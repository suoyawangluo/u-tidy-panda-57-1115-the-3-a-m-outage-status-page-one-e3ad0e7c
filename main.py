import os

ENTRY = (
    "Production's down at 3 a.m.; we answered the pager, we're tracing "
    "the fault over coffee, and we'll update before your refresh finger cramps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
