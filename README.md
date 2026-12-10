# Sauvage at Home: One DIY Recipe — make.fun bounty entry

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Bradestudio/sauvage-at-home-diy-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Bradestudio/sauvage-at-home-diy-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

## The entry

> Sauvage at Home — 30 ml EDP, 15% concentrate
>
> Blend (90 drops ≈ 4.5 ml). Base first: 18 drops 10% ambroxan, 18 drops 10% vanilla absolute. Heart next: 16 drops lavender, 8 drops Sichuan pepper CO2 extract, 6 drops star anise. Top last: 24 drops Calabrian bergamot (bergapten-free/FCF). Stir, cap, rest the concentrate 48 hours.
>
> Dilute: add 25.5 ml perfumer's alcohol (96% ethanol) for 30 ml at 15%. Macerate 2 weeks in a cool, dark place, shaking daily the first week, then filter into a dark-glass spray bottle.
>
> Safety: patch-test one drop on the inner arm, wait 24 hours. Alcohol is flammable — no flames or heat while mixing. Work with ventilation. Store cool, dark, out of reach of children; bergamot can sensitise skin in sun, so use FCF oil and avoid sun on freshly sprayed skin.

787 characters.

## Why it works

An original inspired-by formula, not the commercial one, built on the public note architecture: Calabrian bergamot on top, Sichuan pepper, lavender and star anise in the heart, ambroxan and vanilla at the base. Every material carries a measurable proportion in drops (90 drops ≈ 4.5 ml concentrate, diluted with 25.5 ml alcohol to 30 ml at 15% EDP), the mixing order is believable (base, then heart, then top, so the heavy notes anchor first), and the timings are real: 48 hours for the concentrate to rest, 2 weeks of maceration after dilution. Safety is complete: patch test, flammable-alcohol care, ventilation, and storage — plus the perfumer's detail that matters for bergamot, use bergapten-free (FCF) oil.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — 1–1000 characters, all six notes present, mixed base → heart → top, drops totalling 90, maceration timings, dilution and final concentration, and all four safety notes — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
