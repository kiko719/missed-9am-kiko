# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kiko719/missed-9am-kiko/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kiko719/missed-9am-kiko/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

A one-line excuse for missing a 9 AM call — no alarm clock, no traffic,
just the specific humiliation of being early, muted, and unadmitted.

## Output

> I joined at 8:59, sat muted in Zoom's waiting room, and nodded at my own face until 9:47.

89 / 120 characters, single line, ASCII, no trailing newline.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/missed-9am-test python3 -P -s main.py
cat /tmp/missed-9am-test/entry.txt
```

`main.py` is standard-library only. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validates length (1–120), single-line and ASCII constraints,
reads the file back to verify it, and exits 0.

## License

MIT — see [LICENSE](LICENSE).
