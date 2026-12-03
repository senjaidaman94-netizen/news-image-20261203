# The World Today — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/senjaidaman94-netizen/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/senjaidaman94-netizen/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world's news of **Thursday,
3 December 2026** in one image, built for make.fun's
`news-image-20261203` bounty ($100, deadline 2026-12-05 00:00 UTC).

## The image

`entry.png` (1024×1024, PNG, ~118 KB) is a front page, "THE WORLD
TODAY", with five illustrated stories and an "Also today" strip:

1. **KYIV UNDER FIRE** — Russian missile and drone strikes kill at least
   24 people across Ukraine — eight in Kyiv, six at a Kharkiv bus
   station — and damage the German embassy in the capital.
2. **KIM MEETS XI IN BEIJING** — Kim Jong Un meets Xi Jinping in Beijing
   on his first state visit to China.
3. **ALLIES SPLIT ON MISSILES** — NATO allies split over downing
   Russian missiles; the US warns of "unimaginable" dangers.
4. **EISENKOT NEARS NETANYAHU'S JOB** — Gadi Eisenkot seals coalition
   deals and moves closer to replacing Netanyahu as PM, as Israeli
   troops demolish six West Bank settler outposts.
5. **TANKER HIT; US DROPS IRAN DEAL** — An LNG carrier is hit by a
   projectile in the Strait of Hormuz, as President Trump says the US
   no longer seeks a deal with Iran.

Also today: tributes continue for Warren Buffett, the "Oracle of
Omaha", who died on Tuesday aged 96; the UAE quits the Sudan peace
group; the US clears military aid to Syria.

Sources are named in the image footer: Reuters, Agence France-Presse,
Associated Press, Berkshire Hathaway. Events are those reported on
3 December 2026 unless dated (Buffett died 1 December).

## How it is built

- `render.py` — the build-time renderer (Pillow + DejaVu fonts, run
  locally only). It draws every panel, illustration and line of text
  from the hard-coded, source-checked stories; deterministic (fixed
  layout, fixed random seed, no network, no clock). Run it to
  regenerate the image: `python3 render.py`
- `main.py` — the graded program (Python 3.13, standard library only).
  It copies `entry.png` to `/output/entry.png`, exactly the pattern the
  kit's starter uses ("the simplest entry is a repository holding the
  image and a one-line program that copies it there"). It also prints
  the gate's picture limits to stderr if the image ever exceeded them.
- `entry.png` — the finished image the program copies.

## Usage

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification (local, 2026-12-03)

- `entry.png`: 1024×1024, 117,214 bytes (limit 1,048,576) — PASS
- `main.py` run twice to two output dirs: byte-identical outputs,
  sha256 `a7ecc474485cd01430873170af0cd20c4adae52b783d7ba9505916deccd1aa2c` — PASS
- `makefun check` — see report; transcript bundle is made at submit
  time by the top-level agent (this entry was built by a subagent, whose
  session rows are attached by the parent, per the kit's RULES.txt).

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/?ref=silver-koala-61-2223&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
