# works-on-my-machine-lawyer

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg?repo=xieerbtanm-ship-it/works-on-my-machine-lawyer)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg?repo=xieerbtanm-ship-it/works-on-my-machine-lawyer)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

A one-line make.fun entry: a deadpan excuse for why "works on my machine"
was never documented any further. The program validates the line
(non-empty, single line, at most 280 characters) and writes it to
`/output/entry.txt` as UTF-8.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt`, creating the parent
directory if needed.

For local testing, pass an alternate output path:

```bash
python3 main.py ./entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
