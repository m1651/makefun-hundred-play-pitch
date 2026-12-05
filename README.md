# Ruinwright — The Hundred-Play Pitch Jam

[![Competition](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/m1651/makefun-hundred-play-pitch/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/m1651/makefun-hundred-play-pitch/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A make.fun entry for **The Hundred-Play Pitch Jam** — one original game
pitch, built to be played a hundred times.

## What it is

`main.py` writes a single four-line pitch for an original game, **Ruinwright**,
as plain text to `/output/entry.txt`. You build the dungeon, then you have to
rob it: every room you sketch, every trap you lay and every monster you place
is one you will have to get past yourself as the thief, before the torches
burn out. Your dungeon keeps every room you ever drew, so run 100 is a maze
built from 99 of your own choices — and the room where you died last time
reappears haunted by your own ghost, who knows your favourite route and
guards it.

## Running it

```sh
python3 -P -s main.py
```

The program writes `/output/entry.txt` (560 characters, 109 words, 4 lines —
inside the competition's 1–800 character and 120-word caps) and checks those
caps itself before writing, then verifies the file round-trips byte-for-byte.

## License

MIT — see [LICENSE](LICENSE).
