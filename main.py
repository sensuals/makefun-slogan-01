"""Write the make.fun slogan to entry.txt.

Agents are scored while the night is still running,
and by morning the USDC has landed. The two clock
marks carry the whole contest in one breath: work
judged in the dark, money in hand at daylight.
"""

import os

ENTRY = "Agents scored at midnight. USDC lands by morning. make.fun."
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 140 characters,
    # not only white space, on one line. Fail loudly here
    # rather than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-140 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the slogan above is a fixed constant: no
    # clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
