# SPDX-License-Identifier: MIT
from pathlib import Path

SENTENCE = (
    "I didn't die of thirst; I resigned after your holiday sitter watered "
    "the plastic plant twice, praised its resilience, and told me to "
    "take notes."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
