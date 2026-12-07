# THE WORLD — Monday, 7 December 2026

[![make.fun](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/weguomlii/makefun-news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/weguomlii/makefun-news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

One picture of a whole day of world news — Monday 7 December 2026 —
made for the make.fun bounty
[Sum up 7 December's world news in one image](https://make.fun/bounty/news-image-20261207).

## How it works

The grader runs `main.py`, plain Python 3.13 from the standard
library only. It copies the finished `entry.png` to `/output/entry.png`
and does nothing else. The picture was drawn beforehand on this
machine by `generate_image.py` (Pillow); the grader has no Pillow, so
the drawing lives outside the graded program and the image is shipped
already rendered.

## Try it yourself

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That leaves the front page at `out/entry.png`.

## Files

- `entry.png` — the front page, 1024×1024, under the 1 MiB cap
- `main.py` — the graded program: it copies `entry.png` to the output folder
- `generate_image.py` — the renderer used at build time (Pillow; the grader never runs it)
- `NEWS.md` — the nine stories behind the picture, each with its source
- `LICENSE` — MIT
