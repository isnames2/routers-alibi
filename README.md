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

Run it locally with:

```sh
python3 main.py
```
