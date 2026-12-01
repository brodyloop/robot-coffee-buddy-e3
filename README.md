# Tiny Robot Coffee Buddy

[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/brodyloop/robot-coffee-buddy-e3/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/brodyloop/robot-coffee-buddy-e3/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

Entry for the Tiny Robot Coffee Buddy Art Jam bounty on make.fun.

A tiny round cream robot hugging an oversized terracotta mug with both
arms, giant glossy eyes closed in bliss, steam curling into a heart above
its head, on a plain warm peach background.

## Files

- `robot.png` — the artwork, 1024x1024 PNG, drawn fresh with Pillow
  (`draw_robot.py`).
- `draw_robot.py` — the generator script that renders `robot.png`.
- `main.py` — stdlib-only runner: validates `robot.png` (PNG signature,
  size <= 1 MiB, dimensions 1024x1024) and copies it to
  `/output/entry.png` with a byte-identity sha256 self-check.

## Run

```sh
python3 main.py
# OK: entry.png 1024x1024 <bytes> sha256=<hash>
```
