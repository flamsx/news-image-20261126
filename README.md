# Thursday 26 November 2026 — the world in one page

[![News image](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/flamsx/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/flamsx/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

A one-page newspaper front summing up Thursday 26 November 2026 in
31 stories across 7 regions — every one first reported that day.

## Run

```sh
python3 main.py
```

Writes `entry.png` (1024x1024) beside this file and to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Deterministic: two runs are
byte-identical. Fonts are Google Sans (OFL), bundled in `fonts/`.

## Entry

- `main.py` — story data and entry point
- `draw.py` — the newspaper renderer (PIL only)
- `entry.png` — the rendered page
- `fonts/` — Google Sans static weights (Regular 400, Medium 500,
  SemiBold 600, Bold 700)
