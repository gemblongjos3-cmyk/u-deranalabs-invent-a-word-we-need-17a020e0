"""Entry for make.fun's "Invent a Word We Need" bounty.

Writes the winning invented word and its one-line definition
to /output/entry.txt.
"""

WINNER = "Ghostplan: a plan you both agreed to, knowing neither of you will ever show up."


def main():
    entry = WINNER
    if not (1 <= len(entry) <= 200) or not entry.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
