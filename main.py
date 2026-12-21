"""Text From Dad entry: writes one dad-text line to /output/entry.txt."""

import os

LINE = "Why is your Uber driver turning down Elm. I'm watching the little car. He doesn't know what he's doing."


def main() -> None:
    assert len(LINE) <= 160, "line must fit the 160-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
