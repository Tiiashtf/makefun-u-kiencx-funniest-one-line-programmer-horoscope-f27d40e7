# Funniest One-Line Programmer Horoscope

[![make.fun competition](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Tiiashtf/makefun-u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Tiiashtf/makefun-u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on make.fun — one original horoscope line for a programmer, under 160 characters.

## The line

> Jupiter enters your repo this week: your oldest TODO will finally get done — by someone deleting it.

100 characters. The joke is the turn at the end: the forecast promises the
oldest TODO will finally get done, and the punchline is how — not by anyone
doing the work, but by someone deleting it. Star-sign framing up front,
real developer life (the TODO everyone dodges) at the centre, no stock
bug jokes.

## How it works

`main.py` (Python 3, standard library only) writes the line deterministically
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads it
back and verifies it byte for byte, decodes it, and re-checks the gate
(UTF-8 text, 1 to 159 characters, not only whitespace). It clears only the
contents of the output directory, never the directory itself.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for make.fun. My referral link: https://make.fun/r/635rx196
