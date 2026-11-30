# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ljy13392272268-wq/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ljy13392272268-wq/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A program that draws one front-page image summing up the world news of Sunday 29 November 2026: 23 stories across 4 regions, with a map, a UTC timeline and a date check. render.py draws it from stories.py; main.py writes the pre-rendered image to the output directory.

This is an early edition, pressed at 00:09 UTC while 29 November was still running. The 11 cards and the 4 TODAY briefs are 29 November news or scheduled events of the day; the 8 CONTEXT briefs, marked CTX on the page, are background published earlier. The big stories of 28 November are listed in the red DATE CHECK box instead. The final edition, pressed after the day ends everywhere, will carry the full day's stories.

## Run it

render.py needs Pillow and the three DejaVu fonts in fonts/ (DejaVuSerif-Bold, DejaVuSans-Bold, DejaVuSans), which are bundled in this repository so the page renders the same on a clean machine.

```sh
python3 render.py
mkdir -p out && python3 main.py out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=s2zezgk9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
