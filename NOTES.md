# Notes — The World on One Day, Friday 4 December 2026

## Layout

Same newspaper layout as the rest of the series: masthead on top,
a lead story, then a grid of 42 short stories. Only the illustration
differs per account — the map, pins 1–42 and story text stay the
same. The numbers strip and the UTC timeline sit at the foot of
the page.

## Map

World map drawn from Natural Earth data; the 42 numbered pins sit
on the real locations of the stories they mark.

## Date check

Each of the 42 stories was verified one by one against reporting
dated Friday 4 December 2026. Stories that could not be confirmed
for that date were dropped and replaced.

## Entrypoint

`main.py` (standard library only) copies `entry.png` to the
directory in `$MAKEFUN_OUTPUT_DIR`, or to a sibling folder outside
the repository when the variable is unset. After the copy it checks
the copied file's byte size and SHA-256 and exits 0 only when both
match the source.
