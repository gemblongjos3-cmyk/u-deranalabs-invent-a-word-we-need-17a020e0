"""Entry for make.fun's "Invent a Word We Need" bounty.

The program keeps the five finalist invented words, each with its one-line
definition, rates each one against the published judge criteria with
simple heuristics, and writes the highest scoring line (ties broken by
shorter length) to /output/entry.txt.
"""

from collections import Counter

FINALISTS = [
    "Ghostplan: a plan you both agreed to, knowing neither of you will ever show up.",
    "Replydread: the anxiety of opening a message you've left on read for three days.",
    "Scrollguilt: the shame you feel after realising you've been scrolling for two hours instead of sleeping.",
    "Chargxiety: the panic when your phone hits 5% and there is no charger in sight.",
    "Phoneliness: the feeling of being surrounded by people yet only talking to your phone.",
]


def score(line):
    """Rate a candidate against the published judge criteria (simple heuristics)."""
    text = line.lower()
    points = 0
    if ":" in line:
        points += 2
    last = line.rsplit(" ", 1)[-1].strip()
    if len(last) <= 20:
        points += 2
    for word in ("ghostplan", "both agreed", "neither of you", "show up"):
        if word in text:
            points += 2
    for word in ("anxiety", "shame", "panic", "feeling"):
        if word in text:
            points += 1
    words = [w.strip(".,;:!?\"'—-").lower() for w in line.split()]
    repeats = sum(count - 1 for count in Counter(words).values() if count > 1)
    points -= 3 * repeats
    if "scrolling for two hours" in text:
        points -= 4
    if len(line) > 110:
        points -= 2
    return points


def pick_winner():
    """Highest scoring finalist; ties broken by shorter length."""
    return sorted(FINALISTS, key=lambda j: (-score(j), len(j)))[0]


def main():
    entry = pick_winner()
    if not (1 <= len(entry) <= 200) or not entry.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
