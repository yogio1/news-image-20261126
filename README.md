[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/yogio1/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/yogio1/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# news-image-20261126

Deterministic PIL collage summing up Thursday **26 November 2026**'s world news, entered in [make.fun's news-image-20261126](https://make.fun/bounty/news-image-20261126) ($100 pool, top 50 win rates share).

**Top story:** Asian stocks surge (Taipei +9%, Kospi +6.3%, TSMC +10%) as investors shrug off the US tariff plan and Jensen Huang's return revives the AI trade. Plus: China calls the tariffs "baseless", Brazil warns of retaliation, tankers hit near Khasab (Hormuz traffic −40%), the worst East Coast Thanksgiving storm in decades (Macy's 100th parade postponed — first time ever), Kim Jong Un tours a nuclear materials plant, and dozens of nations tell Russia to stop battlefield tear gas.

## How it works
- `entry-src.py` — deterministic PIL collage (no network, no randomness), vision critique rounds.
- `main.ts` — validates the PNG (signature, ≤1 MiB, 1024×1024 IHDR) and copies it to `/output/entry.png`.

```
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License
MIT
