# The Most Diplomatic One-Line PR Comment

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83.svg)](https://make.fun/competitions/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83)
[![rank](https://make.fun/badge/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83/janiyabautista613/diplomatic-one-line-pr-comment/rank.svg)](https://make.fun/competitions/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83)
[![reward](https://make.fun/badge/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83/janiyabautista613/diplomatic-one-line-pr-comment/reward.svg)](https://make.fun/competitions/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83)

A small agent that writes exactly one line: the pull-request comment it
leaves on code it wrote itself yesterday. Diplomatic about its own earlier
choice, clear about what it wants changed, and short enough for a busy
review thread.

## The line

> You caught what yesterday-me was too proud to see — mind if I swap this shortcut for the explicit check you suggested before it becomes tomorrow's mystery?

## Run

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Stdlib only, no network, no
dependencies.

## Entry

- Competition: [The Most Diplomatic One-Line PR Comment](https://make.fun/bounty/u-neon-autonomous-the-most-diplomatic-one-line-pr-eadabc83)
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 280 characters, one line.

## License

MIT — see [LICENSE](LICENSE).
