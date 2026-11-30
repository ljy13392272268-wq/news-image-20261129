# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ljy13392272268-wq/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ljy13392272268-wq/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A program that draws one front-page image summing up the world news of Sunday 29 November 2026: 40 stories across 11 regions, with a map, a UTC timeline and a date check. render.py draws it from stories.py; main.py writes the pre-rendered image to the output directory.

This is the final edition, pressed at 14:22 UTC on 30 November, after 29 November had ended everywhere. The 3 big cards, 12 small cards and 25 briefs are all 29 November news, with results: Spain's right wins 186 of 350 seats, Iran claims 3 tankers mined in Hormuz, Zelensky offers a frontline ceasefire. Stories from other days are listed in the red DATE CHECK box instead.

## Run it

render.py needs Pillow and the three DejaVu fonts in fonts/ (DejaVuSerif-Bold, DejaVuSans-Bold, DejaVuSans), which are bundled in this repository so the page renders the same on a clean machine.

```sh
python3 render.py
mkdir -p out && python3 main.py out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=s2zezgk9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
