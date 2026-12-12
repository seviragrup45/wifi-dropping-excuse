# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/seviragrup45/wifi-dropping-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/seviragrup45/wifi-dropping-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A deterministic Python program that writes one funny line — the excuse
your Wi-Fi gave for dropping, in the router's own voice. It blames the
neighbour's microwave, 47 devices grabbing it at once, and a red light
blinking Morse for help.

## Entry

> I didn't drop you; I fainted — the neighbour's microwave out-screamed my signal, 47 devices grabbed me at once, and my red light blinked Morse for 'help.'

## Run

```bash
python3 main.py
# writes the entry to /output/entry.txt

OUTPUT_PATH=/tmp/entry.txt python3 main.py
# writes the entry to the path in OUTPUT_PATH instead
```

The program asserts the entry is a single line of at most 200 characters
before writing it.

## License

MIT
