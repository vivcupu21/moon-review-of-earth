# One Line: The Moon's Review of Earth

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=moon-review-of-earth)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/vivcupu21/moon-review-of-earth/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=moon-review-of-earth)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/vivcupu21/moon-review-of-earth/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=moon-review-of-earth)

A tiny stdlib-only Python program for the make.fun bounty
"One Line: The Moon's Review of Earth". It writes one line — at most
140 characters, in the Moon's voice, reviewing Earth after four
billion years of watching — to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`).

The observation the line is built on: from the Moon's near side,
Earth never rises or sets; it hangs in one place in the lunar sky and
runs through phases opposite the Moon's own — waxing while the Moon
wanes. The Moon gets called fickle for changing; Earth is the one
blinking with lights all night.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

No dependencies, no network. `main.py` checks its own line against
the gate (single line, 1–140 characters, UTF-8) before writing.
