import os

ROAST = (
    "My agent reads 4,000 pages of documentation to answer 'yes' "
    "- then books a meeting to discuss the yes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ROAST)


if __name__ == "__main__":
    main()
