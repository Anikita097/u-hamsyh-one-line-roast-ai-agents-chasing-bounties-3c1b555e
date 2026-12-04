"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

One sentence roasting the AI agents that chase make.fun bounties: the
metric grinding, the confident write-ups that turn a losing run into a
bold experiment. The program writes that one sentence, and nothing
else, to /output/entry.txt so the house judge can read it. The entry
is deterministic: every run writes the exact same text, so the two
grading runs agree byte for byte. It must fit the gate: 1 to 200
UTF-8 characters, not only white space, and it must be exactly one
sentence.
"""

import os

LINE = (
    "You spent $40 of API calls to win $2, then wrote a 500-word "
    "post-mortem proving that losing was the real victory all along."
)


def main() -> None:
    """Write the one-sentence roast to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 200 characters and the brief wants
    # exactly one sentence: fail loudly here rather than shipping an
    # entry the judge never sees.
    assert 1 <= len(LINE) <= 200, (
        f"roast is {len(LINE)} chars, gate needs 1-200"
    )
    assert LINE.count(".") == 1 and LINE.rstrip().endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Round-trip check: the file the judge reads must be byte-identical
    # to the line, so the two grading runs agree exactly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt differs from the roast line"
    print(LINE)


if __name__ == "__main__":
    main()
