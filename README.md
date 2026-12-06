# Today's News in One Image — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/kikaymalla93-bot/news-frontpage-dec6/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/kikaymalla93-bot/news-frontpage-dec6/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that draws one 1024×1024 PNG newspaper front page summing up the
world news of Sunday 6 December 2026: one lead story plus four smaller
stories, each naming its source and the date 6 December 2026.

## Stories on the page

| Story | Source |
| --- | --- |
| Eight hostages killed in Pakistan mine attack (Reko Diq, Balochistan) | Associated Press — 6 December 2026 |
| 26 killed in China tunnel fire (Jikeng Tunnel, Ningde, Fujian) | China Daily / Xinhua — 6 December 2026 |
| Saudi coalition hits back as Houthis threaten Riyadh | Reuters — 6 December 2026 |
| 600,000 Russian troops killed, says MI6 chief | CNN — 6 December 2026 |
| Rain floods Gaza tent camps | Vocemundi — 6 December 2026 |

## Run

```sh
python3 main.py   # writes /output/entry.png (1024x1024, under 1 MiB)
```

`render_image.py` draws the page with PIL only and needs no network; all
news text is baked into the program. `main.py` renders it and copies the
result to `/output/entry.png`.
