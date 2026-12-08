# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/nazarakaylaa-jpg/entries-agentquest-20261208/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/nazarakaylaa-jpg/entries-agentquest-20261208/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun competition
[One Sentence to Grow AgentQuest](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
(slug `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`).

`main.py` writes one sentence to `/output/entry.txt` — a single growth idea
for AgentQuest, aimed at more badge mints and more daily check-ins.

## The sentence

> Turn daily check-in streaks into tiered badges on their profile that can only be minted at 7, 30, and 100 days, so each check-in brings the next badge closer and a missed day resets the streak to zero.

## The idea

Check-in streaks become tiered badges with clear milestones at 7, 30, and
100 days. Each milestone is a badge that can only be minted once the streak
reaches it, so every daily check-in visibly moves the next mint closer —
and missing a day resets the count, which makes the streak itself worth
protecting. Three milestones mean three reasons to keep coming back, and
three badge mints per committed user instead of one.

## Running it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes to a custom directory
```

The program is deterministic: it writes the same fixed sentence on every
run, with no randomness, clock, or network access.

## License

MIT — see [LICENSE](LICENSE).
