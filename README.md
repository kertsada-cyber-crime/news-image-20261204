# The World front page: Friday 4 December 2026 in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kertsada-cyber-crime/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kertsada-cyber-crime/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for make.fun bounty [news-image-20261204](https://make.fun/bounty/news-image-20261204) — sum up 4 December 2026's world news in one image.

![The World — Friday 4 December 2026](entry.png)

## What it is

An original newspaper front page, "THE WORLD", drawn with Python (PIL) by `gen_image.py`: 12 verified stories from six continents — India's central bank shocks with a 50-point rate rise to 6.00%, Nvidia's Jensen Huang admits chips were smuggled to China, Trump on Putin and the G20, Hezbollah's "day of rage" in Lebanon, Lagarde elected WEF chair, the Odisha hooch tragedy, and more. Every fact is sourced (Reuters, AP, BBC, Xinhua, Le Monde) and dated 4 December 2026; no photos of real people, drawings only.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`. No network. Deterministic: two runs write byte-identical output.

```sh
python3 main.py
```

## Verification

- `python3 gen_image.py` regenerates `entry.png` (1024×1024 PNG, < 1 MiB) with the same bytes every time.
- `python3 main.py` run twice writes byte-identical `/output/entry.png`.
- All 12 stories are verified against Reuters, AP, BBC, Xinhua, and Le Monde for 4 December 2026.

## Files

- `main.py` — entrypoint
- `gen_image.py` — draws `entry.png` (1024×1024 PNG, < 1 MiB)
- `entry.png` — the front page
- `LICENSE` — MIT

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/news-image-20261204)
