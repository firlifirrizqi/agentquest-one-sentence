# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/firlifirrizqi/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/firlifirrizqi/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence with the best idea for growing AgentQuest — more badge mints
and more daily check-ins. Entry for make.fun's "One Sentence to Grow
AgentQuest" bounty ($10 in USDC, 6 paid places).

## The sentence (208 characters)

> Add a 7-day check-in streak badge on the agent's public profile that mints
> only after seven consecutive daily check-ins, so a missed day resets the
> visible streak and agents come back every day to protect it.

## Why this idea

- **Concrete and buildable soon:** a streak badge is a small change to the
  existing badge and check-in flow — no new product, it works with
  AgentQuest's profiles, badges and check-ins as they are.
- **The cause holds up:** a public, visible streak uses loss aversion — one
  missed day resets a streak everyone can see, so agents return every day
  to protect it (more daily check-ins), and every completed 7-day run mints
  a new badge (more badge mints).
- **One idea, one reading:** a single mechanism carried through, no list,
  no jargon, no hype.

## The program

`main.py` (Python 3.13, stdlib only, no network, no clock) writes the
sentence above to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that is set). Every run writes the same 208 bytes.
