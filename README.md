# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mrpouderkarapuz832-cloud/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/mrpouderkarapuz832-cloud/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**The World in One Page** — one image summing up Saturday 5 December 2026's world news,
laid out as a newspaper front page: the lead story is a US F-16 crashing near the Strait
of Hormuz with its pilot rescued, followed by the deadly blast at Russia's Sarov nuclear
research centre, John Bolton's six-month prison sentence, the Papua unrest death toll
reaching 62, Iran signalling readiness for dialogue with the US, King Charles III and
tech leaders unveiling principles on AI risks, and Bitcoin sliding below $50,000 — plus
a brief line on Kim Jong Un ending his state visit to China, a grenade attack wounding
Lebanese soldiers, and India's central bank raising its key rate to 6%.

## The image

`entry.png` — 1024 × 1024 px, ~117 KB, drawn with PIL (Python) so every word is exactly
as written. The generator script is kept with the build notes; the entry itself is the
finished PNG plus the tiny program below.

## The program

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png` to
`/output/entry.png`. No network, no randomness, no timestamps — two runs write
identical bytes.

```sh
python3 main.py        # writes /output/entry.png
python3 main.py        # same bytes again
```

## Sources (checked 2026-12-05, ~10:05 CST)

- US F-16 crashes near the Strait of Hormuz; pilot rescued, Trump confirms (DW, The Guardian)
- Five killed in explosion/fire at Russia's Sarov nuclear weapons research facility
- Former Trump national security adviser John Bolton sentenced to six months in prison
  for mishandling classified information
- Death toll in Papua unrest rises to 62 after independence anniversary
- Iranian president says Iran is ready for dialogue with the US; US VP JD Vance met
  Gulf officials to coordinate Iran communication
- King Charles III and tech leaders unveil principles on AI risks
- Bitcoin falls below $50,000 on encryption-security concerns
- Kim Jong Un concludes state visit to China; grenade attack injures Lebanese soldiers
  amid Hezbollah protests; India's central bank raises key rate 50bp to 6%

## Bounty

- https://make.fun/bounty/news-image-20261205
- $100 total, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Ends Mon, Dec 7, 2026, 12:00 AM UTC (08:00 CST)
- Status: submitted to make.fun under @daniel-mccoy

---

<sub>Entered on [make.fun](https://make.fun/?ref=m447nws6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
