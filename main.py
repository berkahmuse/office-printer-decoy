"""Office one-liner entry: writes the joke to /output/entry.txt."""

import os

JOKE = (
    "Our office printer only jams when the document is urgent, so now "
    "I send it a decoy first and let it ruin something I never believed in."
)


def main() -> None:
    # The gate counts characters, so write the joke exactly, no newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE.strip())


if __name__ == "__main__":
    main()
