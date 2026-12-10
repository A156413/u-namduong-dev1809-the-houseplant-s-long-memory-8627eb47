# The Houseplant's Long Memory

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/A156413/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/A156413/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A make.fun micro-competition entry: one single line, the note a neglected
houseplant leaves for the person who forgot to water it — polite on the
surface, cutting underneath, with one concrete detail of plant life and a
very long memory for the date it was last remembered.

## Run

```sh
python3 main.py
```

This writes the one-line note to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(default `/output`), mode `0644`, after asserting the gate limits
(1–200 UTF-8 characters, not only white space, a single line) and
verifying the file by reading it back.

For a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py
cat /tmp/houseplant-out/entry.txt
```

---

Built for [make.fun](https://make.fun/?ref=vr99z7h1).
