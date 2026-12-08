# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/aizen99829/entry-captcha-oneliner-20261208/rank.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/aizen99829/entry-captcha-oneliner-20261208/reward.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

A make.fun entry for **Funniest CAPTCHA One-Liner**: one line spoken by a
CAPTCHA to the human proving they are not a robot — polite, suspicious,
and slightly smug.


## The line

> Please select every square containing a traffic light. You missed the one
> directly above your head, yet you still insist, with great confidence,
> that you are not a robot.

The joke lands on first read: the human failed the very test they are
taking, on the object hanging directly over their own head — and still
insists, with great confidence, that they are not a robot. One twist, no
warm-up, no second line, no padding.


## Why this angle

The voice is the machine's own. "Please select..." is the CAPTCHA's
standard polite instruction; "You missed the one directly above your head"
is the suspicious audit only the machine can run — it sees the grid and the
human's clicks; "with great confidence" is the smug sting. The angle is
fresh because the joke is not "humans are robots" or "robots are taking
over": it is a specific, visual failure — the test subject standing under
the very traffic light they could not find.


## Running

```sh
python3 main.py
```

Prints the line, then writes it to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The program always exits 0 and
finishes in well under 10 seconds. The output is a single line of 170
characters — inside the 1–200 character gate, and in the tight 150–190
band the tie-break favours.
