"""Explain Your Job to Grandma in One Line — make.fun one-liner entry.

Brief: explain a modern job in one sentence, at most 25 words, so a
grandmother understands it and laughs. Plain words, tight phrasing,
relatable, original.

Jobs and angles I tried:
- UX designer: I make phone buttons so clear even Grandpa cannot
  press the wrong one.
- Prompt engineer: I get paid to ask a computer questions politely
  until it does my homework for me.
- Social media manager: I post pictures on the internet all day and
  my boss calls it marketing.
- Data analyst: I stare at numbers until they confess which
  customers are about to leave.
- Influencer: companies pay me to hold their soap on camera and
  pretend I just discovered it.
- Software tester: I break computer programs on purpose so customers
  do not break them by accident.

The UX line won: every word is plain, Grandma immediately gets what
the job is (buttons on phones), and the Grandpa punchline is aimed
exactly at her — she has watched him press the wrong thing. The
prompt-engineer line is topical but needs her to know what asking a
computer questions means, which breaks the brief.
"""

import os

LIMIT = 200
MAX_WORDS = 25

# Second pass: "big and clear" is the detail Grandma herself cares
# about, and it sets up the Grandpa punchline better than "clear"
# alone.
LINE = (
    "Grandma, I make the buttons on phones so big and clear that "
    "even Grandpa can't press the wrong one."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    # One sentence: a single terminal period at the end.
    assert LINE.endswith(".") and LINE.count(".") == 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
