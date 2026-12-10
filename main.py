"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (UTF-8, 1-500 chars).
Standard library only; deterministic. The letter is one specific moment
(a FOMO buy at the top off a friend's screenshot), the plain cost, and
one rule to hold on to — written as a letter, not advice.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the screenshot? Your friend's coin was up 400%, so you bought "
    "$300 at the very top without reading one line about it. A week later it "
    "was worth $82, and the group chat had gone quiet.\n"
    "\n"
    "You didn't lose money to the market. You lost it to a picture of "
    "someone else's win.\n"
    "\n"
    "So here's the rule: if you can't explain what it does in one sentence, "
    "you don't buy it. Not ever. Not even when everyone is cheering.\n"
    "\n"
    "Hold on to that sentence. It's worth more than the $218.\n"
    "\n"
    "— Me"
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER
    assert 1 <= len(text) <= 500, f"letter is {len(text)} chars, must be 1-500"
    assert text.strip(), "letter must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
