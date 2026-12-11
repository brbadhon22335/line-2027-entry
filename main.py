"""Write the one-line 2027 Bitcoin and AI prediction to /output/entry.txt."""

import os

LINE = (
    "I put it at 60%: by Dec 31, 2027, an AI agent trusted to move Bitcoin "
    "alone will publicly lose or freeze over $10,000, and its owner will "
    "blame the prompt, not the keys."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
