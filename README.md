# The World on One Day — Friday 4 December 2026

A single 1024×1024 newspaper-style image covering 42 news stories from
Friday 4 December 2026.

## Layout

- **Newspaper front page** — masthead, headline columns and story blocks,
  one day of world news on a single page.
- **Numbers strip** — the day's key figures at a glance.
- **UTC timeline** — the day's events laid out along a 24-hour UTC axis.
- **Natural Earth map** — story locations pinned on a real world map.

## Reproduce

```sh
python3 main.py
```

Copies the bundled `entry.png` (977,823 bytes) to `MAKEFUN_OUTPUT_DIR`,
or to a sibling `output-acct020` folder when that variable is unset,
then verifies the copy's size and SHA-256. Stdlib only; nothing is
written inside the repository.

## Date check

Every story was checked against reporting dated Friday 4 December 2026
before it was placed on the page.
