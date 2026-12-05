# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/DeForest-Dai/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/DeForest-Dai/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A single dense broadsheet page for Friday 4 December 2026, carrying 40 stories that were each first reported on that day. The top row holds three lead cards (a fatal blast at Russia's Sarov nuclear arms centre, Nvidia's Jensen Huang before the Senate, and Bitcoin sliding under $50,000), followed by a 12-card grid of the day's other major items, a dotted world strip whose red pins match story numbers 1–15, and 25 numbered one-line briefs. Every story names its outlet and date, and a DATE CHECK footer lists three 3 December stories that were deliberately left out for being the wrong day. All artwork is original vector-style drawing produced by `draw.py` with Pillow (no photographs, no copied assets); `main.py` uses only the standard library and simply copies the rendered `entry.png` into the output directory, so both grader runs produce identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# re-render locally with: python3 draw.py
```

The image is 1024×1024 and under 1 MiB; the program runs twice with identical bytes and no network. Layout order on the page: navy masthead, three lead cards, a 3×4 grid, the pinned world strip, two columns of briefs, a black markets tape, and the DATE CHECK footer.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ttr5dwt0&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
