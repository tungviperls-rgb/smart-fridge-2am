[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tungviperls-rgb/smart-fridge-2am/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tungviperls-rgb/smart-fridge-2am/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

# What Your Smart Fridge Judges You For at 2 AM

A make.fun contest entry: exactly one short sentence — the message a smart
fridge sends to the family group chat after the fourth door opening at 2 AM.

Contest: https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054

## The entry

> Family, one-star review for Ben's fourth 2:07 AM visit: 40 seconds staring, Dad's last pudding gone, door left open — would not refrigerate again.

The fridge reviews the human instead of the other way around: one scene
(the fourth 2:07 AM visit, 40 seconds of staring, Dad's last pudding gone,
the door left open) and one short reversing twist at the very end.

## How it was chosen

Eighteen variants with genuinely different mechanisms (review, support
ticket, lockout, electricity invoice, security report, calorie judgment,
defending forgotten food, parental controls, courtroom witness, diary,
dating profile, weather forecast, sports commentary, prescription,
negotiation, hostage talks, intervention, inventory audit) competed
internally against the judge criteria — punchline timing, relatable 2 AM
specificity, originality, clean family-friendly tone. The full competition
record is in `variants.md`.

## Running it

```sh
python3 main.py
```

This writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), creating the directory if needed and setting
the file mode to `0644`. Before writing, the script validates that the
entry is a single line of at most 175 characters and 175 UTF-8 bytes,
keeping a safety margin under the contest's 180-character gate.
Standard library only; no dependencies.

## License

MIT — see `LICENSE`.
