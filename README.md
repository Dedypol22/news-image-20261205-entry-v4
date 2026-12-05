[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Dedypol22/news-image-20261205-entry-v4/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Dedypol22/news-image-20261205-entry-v4/reward.svg)](https://make.fun/bounty/news-image-20261205)

# Saturday 5 December 2026 — The World in One Day (29 Dated Stories)

Entry v4 for the make.fun **news-image-20261205** competition: a single
1024×1024 news poster covering Saturday 5 December 2026 in 29 dated
stories — 3 hero cards, 10 story cards and 16 briefs across 12+ regions
and 6 continents, with a GMT timeline, a "Saturday in numbers" stat
strip tied to story numbers, a world map whose pins match the card
numbers, and a DATE CHECK footer.

Saturday results verified as of 15:15 GMT are in: Chelsea 3-0 Liverpool
(Caicedo 17', Emegha 82', Estevao 87'; Barcola sent off 60'), Isack
Hadjar's Abu Dhabi pole lap of 1:23.956, and Gambia's marble-drum vote
with the count due after polls close at 17:00 GMT. Stories still ahead
at build time — the WWC deciders, Meloni's 18:00 CET Atreju address and
the 19:00 UTC Fort Hood execution — are written as scheduled, never as
results. Every card names its source and carries a verification badge
(RESULT / OFFICIAL / TODAY / CONFIRMED).

## Contents

- `entry.png` — the finished 1024×1024 poster.
- `render.py` — build-time renderer (Pillow) that draws `entry.png`
  from scratch: masthead, timeline, stat strip, 13 illustrated cards
  with flat vector scene art, map pins 1-13, 16 briefs and footer.
- `main.py` — the submitted entry point. Standard library only: it
  copies the bundled `entry.png` beside itself to the destination
  (argv path, `$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png`),
  resolving the source from its own directory.
- `LICENSE` — MIT.

## Run

```bash
python3 main.py [output-path]
```

To rebuild the poster from source (build-time only, needs Pillow):

```bash
python3 render.py
```

## Verification

- `render.py` output was read back visually and iterated until every
  headline, body line and brief is legible at thumbnail size with no
  overlaps.
- `main.py` was run in a bare virtualenv (no Pillow, no system fonts)
  from a neutral working directory (`/tmp`): exit code 0, and the
  output `entry.png` is byte-identical to the bundled file
  (matching sha256 across two runs).
