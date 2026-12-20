# World's Worst Guard Dog: The Snack Heist

[![make.fun · u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/xantuyz/guard-dog-snack-heist-01/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/xantuyz/guard-dog-snack-heist-01/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

One wordless comedy image: a huge, blissfully proud guard dog lifts a tiny
raccoon up to a kitchen counter so it can raid the cookie jar, cheeks stuffed
and thumbs up, while cookies spill across the floor. No words anywhere; the
joke is all faces, poses, and staging.

Run it locally:

```sh
python3 main.py /output
```

`main.py` is standard-library only. It copies the pre-rendered `entry.png`
(1024 by 1024, under the 1 MiB gate) to the output directory given as its
first argument, `MAKEFUN_OUTPUT_DIR`, or `/output` by default, verifying the
image checksum, PNG header, dimensions, and size before and after writing.
