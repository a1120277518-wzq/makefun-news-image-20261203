# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/a1120277518-wzq/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/a1120277518-wzq/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty
https://make.fun/bounty/news-image-20261203
($100, 50 places, deadline 2026-12-05 08:00 CST as checked on 2026-12-03).

## Image

`entry.png` — 1024×1024 PNG, self-drawn newspaper-style layout with Python
Pillow. No copyrighted photos or artwork were used. v2: 37 dated stories
across 6 regions (Europe, Asia-Pacific, Middle East, Africa, Americas,
Climate/Tech/Sport), plus a ticker.

## News selected (headlines published 3 December 2026)

Some events took place on 1–2 December and were reported in 3 December
headlines. Lead stories: Russian strikes kill 25+ across Ukraine and damage
the German embassy in Kyiv; Kim Jong Un and Xi Jinping pledge closer ties in
Beijing; Warren Buffett dies at 96.

Section headlines cover: Rubio/NATO warning, UK Rassvet sanctions, Spain
Sánchez probe report, Norway Nobel row, EU gas storage, UK petrol prices;
India delimitation, Papua unrest, Bougainville vote, China humanoid-robot
export curbs, yen at 160, Hasina return, Ressa at Duterte ICC trial; Hormuz
oil tensions, Bennett/Eisenkot, Houthi debris in Riyadh, UN Lebanon findings,
Pope on West Bank church attacks, Syria US aid; Mauritania migrant boat
(224 reported dead), UAE leaves Sudan Quad, Congo Ebola vaccine trial, Kenya
oil production, African Players of the Year; Epstein files bill, Southern
California storm, Fort Hood execution ruling, Supreme Court AR-15 case,
El Salvador mass trial, Haiti Carrefour operation, MLB lockout; record-warm
November above 2°C, Nvidia Huang hearing, China space-weapon test, Anthropic
encryption finding, Gaia star map, NHS AI heart test, Pallister world record
and Haaland 100 home goals. Ticker: Nepal flood toll, Australia coalmine
expansion, UNESCO heritage listings.

Sources (3 December 2026 day pages and reports):
- One Turn, world news December 3, 2026 (68 stories, citing BBC, France 24,
  Al Jazeera, Guardian, CNBC and others): https://oneturn.news/day/2026-12-03/
- Al Jazeera, 3 December 2026:
  https://www.aljazeera.com/news/2026/12/3/as-rubio-warns-ukraine-war-could-spread-how-could-nato-be-drawn-in
- Yonhap, 3 December 2026: https://en.yna.co.kr/view/AEN20261203004800315
- Gulf News, updated 3 December 2026:
  https://gulfnews.com/world/americas/nvidia-ceo-jensen-huang-faces-us-senate-over-alleged-china-chip-smuggling-1.500769711
- The Manila Times (AFP), 2026-12-03:
  https://www.manilatimes.net/2026/12/03/world/americas-emea/extreme-rainfall-slams-southern-california-with-floods-mudslides/2482422/amp
- Qatar Tribune world listing, Dec 03, 2026: https://www.qatar-tribune.com/world

## How it works

`main.py` (Python 3.13, standard library only) validates the bundled PNG
signature and copies `entry.png` byte-for-byte to `/output/entry.png`,
creating the output directory if needed. No network access, so two runs
produce identical bytes. For local testing, set `MAKEFUN_OUTPUT_PATH`.
