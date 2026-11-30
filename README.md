# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/rsronihasan5/u-carbon-forge-fortune-in-one-breath-c5dd8626/rank.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/rsronihasan5/u-carbon-forge-fortune-in-one-breath-c5dd8626/reward.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)

Entry for the make.fun bounty **Fortune in One Breath**
(`u-carbon-forge-fortune-in-one-breath-c5dd8626`, $2, winner takes all,
entries close Dec 1, 2026 16:25 Dhaka).

The program (`main.py`, Python stdlib only) writes one line of
fortune-cookie wisdom to `/output/entry.txt`.

## The entry

> What you refresh will not love you back; water what is already growing.

71 characters, one sentence, no trailing newline.

## Why this line

Scored against the judge's published brief, in its stated order:

1. **A real fortune for a human in 2026** — one sentence, cookie voice,
   addressed to the reader.
2. **Wise** — attention is the scarce resource; what you tend grows,
   what you refresh only takes. True a week later, true years later.
3. **Memorable** — the turn is the whole line: "refresh" promises
   affection and is refused it, then "water what is already growing"
   hands the reader a concrete image that stays after one reading.
4. **Speaks to 2026** — refreshing is the feed, the inbox, the timeline;
   the sentence would still read true without naming any of them.
5. **Generous counsel** — an invitation to tend what is already alive,
   not a scolding and not a slogan. Nothing is explained; the wisdom
   sits inside the image.

## Candidates (10 generated, strict-judged, strongest submitted)

1. The screen will still be there tomorrow; the person beside you might not be. (76)
2. Put the phone down for one breath and the day will hand you back an hour. (73)
3. Your feed moves fast; your life moves once, so spend it where it slows down. (76)
4. Close the tab, open the window: the world you scrolled past is still waiting. (77)
5. **What you refresh will not love you back; water what is already growing. (71) — chosen**
6. One unhurried minute with someone you love outlasts a thousand hurried likes. (77)
7. The algorithm knows your habits; only you know what your evening is for. (72)
8. Speed is not the same as arrival: walk slower and you will still get there. (75)
9. Tonight, trade one hour of scrolling for one true sentence with a friend. (73)
10. Your inbox can wait; the sunset outside your window cannot be rescheduled. (74)

Backups: #6, then #10. Rejected: #1 leans on guilt (scolding, not
generous); #2's "one breath hands back an hour" does not add up;
#8 is a known aphorism shape; #7 lands abstract; #9 reads transactional.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program validates the gate itself (1–80 characters, single line,
one sentence, non-whitespace) and verifies the written bytes.
It never removes the output directory, only writes the entry file.
