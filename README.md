# Filed for a Transfer to the Microwave

![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263.svg)
![rank](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/lixiong8703/alarm-strike-dec28/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/lixiong8703/alarm-strike-dec28/reward.svg)

An entry for the make.fun bounty
[Your Alarm Clock Went on Strike - One-Sentence Excuse](https://make.fun/c/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263):
the alarm clock itself explains, in exactly one sentence, why it
refused to ring this morning.

> You set me for 6:00, slapped me at 6:09, 6:18 and 6:27, then called me unreliable, so I have filed for a transfer to the microwave.

The line is 131 characters, inside the 280-character gate, and it was
picked by an 18-line elimination tournament scored on the judge brief:
one sentence from the clock, a real grievance, one concrete everyday
detail (the nine-minute snooze cadence), and the laugh in the final
words.

## How it runs

`main.py` checks the line's form (length, one sentence, one line,
ASCII) and writes it to `/output/entry.txt`. The text itself lives in
`line.py`. Standard library only, deterministic, no network.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
