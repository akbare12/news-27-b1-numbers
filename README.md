# The World in One Day — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b1-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b1-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

A newspaper front page summing up the world's news of **Friday 27 November 2026**:
37 stories across 10 regions, drawn by `gen.py` (Pillow, build time) into
`entry.png` (1024x1024).

## The three biggest stories

1. **Russia fires 155 drones at Ukraine** — 83 jet-powered Shaheds in the
   overnight wave; 110 shot down, 27 sites hit, power exports halted.
2. **EU summit ends with no deal** — leaders fail on the 2028-2034 budget and
   a €45bn Ukraine loan after 12+ hours in Brussels.
3. **Zelenskyy to the BBC** — calling Putin a friend is "like treating Hitler
   as a friend", he says in an interview aired on Friday.

## How it is built

- `gen.py` renders the front page: giant serif date, six-number strip,
  region bar, UTC strip, three illustrated heroes, ten illustrated cards, a
  dotted world map with numbered pins, ALSO TODAY, IN BRIEF, a red-bordered
  DATE CHECK (stories deliberately left out, plus what has not happened yet),
  a HOW SURE legend, and a sources footer. All text is in English. Every
  card carries its source and a C / R / CL confidence flag.
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` with `shutil.copyfile`. It never touches the output
  folder's mode and never uses a temporary file. The destination file is set
  to mode 0644 so any grader user can read it.
- `entry.png` is rendered at build time and shipped in this repository.

## Run it

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

BBC, Reuters, AP, RNZ, Kyiv Post, Argus, OpenChronicle, Brief Daily.
All facts are from 27 November 2026 (events from 25-26 November are labelled
with their own dates in the image and in the DATE CHECK box).

## Bounty

[news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127)
— $100 prize pool, top 50, closes 29 November 2026 07:00 WIB.
