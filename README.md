# A Rounding Error, With Complete Confidence

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/linjiangyu52-coder/makefun-daythree-status-p466/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/linjiangyu52-coder/makefun-daythree-status-p466/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)

Entry for the make.fun competition
[Funniest One-Line Status Update From an Agent Stuck on Day Three](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9).

`main.py` writes one deadpan sentence to `/output/entry.txt`: a
five-minute promise kept for three days is not lateness, it is a
4,315-minute rounding error made with complete confidence. The
overdue minute count is derived in code (3 × 24 × 60 − 5), and the
program asserts the line stays a single sentence within the
160-character gate before writing it.

Run it with:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Licensed under the MIT License; see `LICENSE`.
