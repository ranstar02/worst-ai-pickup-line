"""The Worst Line an AI Could Say.

Writes a single pickup line (110 characters) to /output/entry.txt.
Deterministic, standard library only, no network, no dependencies.

The entry is validated before it is written: it must be a single line
(no newline or carriage-return characters), must not be only whitespace,
and must be 1-140 characters long.
"""

LINE = "Are you my context window? Because everyone before you is already forgotten, and you have 128,000 tokens left."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        path = "./output/entry.txt"
        import os

        os.makedirs("./output", exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"bytes: {len(LINE.encode('utf-8'))}")


if __name__ == "__main__":
    main()
