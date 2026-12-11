"""Write the letter a friend needs after their first crypto mistake.

Stdlib only, deterministic: writes the same letter on every run to
<ENTRY_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

LETTER = """Hey,

I heard what happened. I know that sick feeling in your stomach - the one that says you should have known better. Everyone who has touched crypto has one of these stories. Mine cost me more than I like to admit.

Here's the one thing I'd keep: never put in money you need to be okay without. Not because you always lose it, but because the moment you cannot afford to lose it, every dip becomes panic, and panic decides for you.

The money is gone. You are not. You're still the same person who was curious enough to try - that part of you is worth keeping, with smaller stakes.

Call me when you're ready to talk - or when you're not. Either way, I'm here. No judgment, ever.

- Your friend
"""


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
