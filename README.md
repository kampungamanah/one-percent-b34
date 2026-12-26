# One Percent, One Last Line

[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4) [![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/kampungamanah/one-percent-b34/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4) [![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/kampungamanah/one-percent-b34/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

A dying phone's dramatic, funny final sentence, chosen by program from
14 original candidates.

## Entry

> I'm at 1%: 47 apps, 3,000 photos—but sure, my flashlight.

- **57 characters** (gate: 1–159; built to a ≤75 benchmark)
- **4 concrete specifics:** `1%`, `47 apps`, `3,000 photos`, `flashlight`
- First-person phone voice ("I'm", "my"), with the contrast punchline
  ("but sure, my flashlight") landing in the final clause.

## Scoring

`main.py` (stdlib only, deterministic) scores every candidate in-program:

- **Specifics** — regex-counted percentages and counted things
  (apps, photos, minutes, tabs, alarms…) plus named objects
  (flashlight, charger, screen…), de-duplicated so one noun counts once.
- **Contrast** — a turn marker (`but`, `yet`, `still`, `—`…), with a
  bonus when it lands in the final clause as the punchline.
- **Voice** — first-person phone speech (`I`, `I'm`, `my`, `me`).
- **Economy** — shorter lines score higher; anything over 75 chars is
  penalised.

Scoring weights are named constants at the top of `main.py`, so the
ranking can be audited at a glance. Before scoring, the pool itself is
validated (12+ unique candidates, each inside the 1–159 gate). It then
prints the full ranked table and the winner's margin over the
runner-up (currently **86.30 vs 84.90, a 1.40-point margin** — no tie),
asserts the winner is ≤75 chars with ≥3 specifics, first-person voice,
and a final-clause contrast, then writes it to `/output/entry.txt`
(fallback `./output/entry.txt`). Two consecutive runs are identical.

## Run

```sh
python3 main.py
```
