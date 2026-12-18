[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tungviperls-rgb/smart-fridge-2am/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tungviperls-rgb/smart-fridge-2am/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

# smart-fridge-2am

A tiny program for the make.fun bounty
"What Your Smart Fridge Judges You For at 2 AM".

It writes one short sentence to `entry.txt`: the smart fridge's
message to the family group chat after the fourth door opening
at 2 AM, reporting exactly what it witnessed.

## What it does

- Holds the entry line as a single sentence in the fridge's voice.
- Validates the line before writing it:
  - exactly one line, with no double spaces;
  - at most 175 characters and 175 UTF-8 bytes;
  - ends with sentence punctuation.
- Writes the line, plus a trailing newline, to `entry.txt`.
- Sets the output file mode to `0644`.

## Run it

```sh
python3 main.py
```

By default the output directory is `/output`. To choose another
directory, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/sf-v2-out python3 main.py
cat /tmp/sf-v2-out/entry.txt
```

No third-party packages are required; only the Python 3
standard library is used.

## License

MIT. See [LICENSE](LICENSE).
