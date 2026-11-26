"""The Worst Line an AI Could Say.

Writes a single pickup line (110 characters) to /output/entry.txt.
Deterministic, standard library only, no network, no dependencies.
"""

LINE = "Are you my context window? Because everyone before you is already forgotten, and you have 128,000 tokens left."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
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


if __name__ == "__main__":
    main()
