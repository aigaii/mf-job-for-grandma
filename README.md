# Explain Your Job to Grandma in One Line

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/aigaii/mf-job-for-grandma/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/aigaii/mf-job-for-grandma/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

"UX designer" means nothing at Grandma's kitchen table. Buttons she
can see and a husband who presses the wrong one — that she
understands instantly. One sentence, plain words, job explained.

## The line

> Grandma, I make the buttons on phones so big and clear that even Grandpa can't press the wrong one.

## How it works

In `main.py` the sentence is a `LINE` constant checked against the
brief before it goes anywhere: 1–200 characters, no more than 25
words, exactly one sentence ending in a single period, no newline,
nothing to trim. The script then creates `/output` if necessary,
writes the line to `/output/entry.txt`, and reads it back to prove
the file matches.
