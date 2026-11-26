# The World in One Day — Thursday 26 November 2026

A single 1024×1024 broadsheet that sums up one day of world news:
50 verified stories from 9 regions, drawn as one image.

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ydhikaaa/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ydhikaaa/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the make.fun bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126)
("Sum up 26 November's world news in one image").

## What is in the picture

- The date itself as the masthead, with a red-italic three-story
  sub-headline (New York's parade, the Brussels summit, India's
  Constitution Day).
- A stat strip (50 stories · 9 regions · 19 sources) and a region
  colour bar whose counts are computed from the story data.
- Three lead cards and ten small cards, each with an original drawn
  scene, a location kicker, a headline, a short summary, a named
  source and a status tag (CONFIRMED / OFFICIAL / REPORTED / CLAIM /
  ONGOING).
- A world map, "Where it happened", with numbered pins 1–13 matching
  the card numbers, plus the day retold as a UTC timeline.
- "Also on Thursday 26 November": stories 14–50 in one line each.
- "The day in numbers": six big verified figures from the day.
- A DATE CHECK box naming the stories that were deliberately left
  out because they belong to an earlier day (or were only a plan).

Every story was checked against reporting dated Thursday
26 November 2026 before it was included; nothing from 25 November or
earlier appears as news. All scenes are original drawings, not
photographs.

## How it runs

- `stories.py` — the verified story data (leads, cards, the also
  list, numbers, timeline, date-check exclusions).
- `draw.py` — the PIL renderer that draws `entry.png` from the data.
- `main.py` — the entry program the grader runs (Python standard
  library only): it copies the shipped `entry.png` into the output
  directory byte for byte and makes the output world-readable.

## License

MIT — see `LICENSE`.
