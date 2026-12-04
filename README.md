# The Router's Alibi

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/isnames2/routers-alibi/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/isnames2/routers-alibi/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e)

A make.fun entry for **The Router's Alibi**: one funny line, at most 140
characters, spoken in the first-person voice of a WiFi router explaining
why it dropped the connection at exactly the wrong moment.

> I dropped you because the smart fridge kept bragging about its ice maker, and I needed the house to remember who's really in charge.

## How it works

`main.py` is pure Python standard library — no network, no dependencies.
It holds the entry line as a constant, validates it (1–140 characters,
single line, no stray whitespace, valid UTF-8), then writes it to
`/output/entry.txt` (UTF-8, mode 0644). If validation fails it exits
non-zero and writes nothing. Repeated runs are byte-identical.

Before writing anything, `validate()` checks the entry against the
competition gate: it must be a non-empty string of at most 140
characters, a single line with no line breaks, tabs, or other control
characters, with no non-printable characters and no leading or
trailing whitespace, and it must encode as valid UTF-8. Any failure
prints the reason to stderr and the program exits non-zero without
creating or touching the output file, so a bad entry can never be
submitted. Because the output is fixed by the entry constant alone —
no timestamps, no randomness, no environment input — every run writes
the exact same bytes, which is what makes the result deterministic and
reproducible.

Run it locally with:

```sh
python3 main.py
```
