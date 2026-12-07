# One Line, No Mercy: Roast Your Codebase

[![Bounty](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/banggipalok-coder/roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/banggipalok-coder/roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

> Opened this repo at 2am: node_modules committed, .env public, utils_FINAL2.js imports itself, and the only test is 'works on my machine' — a crime scene with git history.

One line, 170 characters (limit: 180). It opens at 2am and stacks four specific, instantly recognisable flaws — committed `node_modules`, a public `.env`, a self-importing `utils_FINAL2.js`, and a test suite consisting of "works on my machine" — before landing the punchline: not a codebase, a crime scene with git history.

## Run

```bash
python3 main.py
```

The program validates that the entry is a single line of at most 180 characters, prints it, and copies `entry.txt` to `$MAKEFUN_OUTPUT_DIR`, to `/output` when that directory exists, or otherwise to `./output/`. It uses only the Python standard library and produces identical output on every run.

## Files

- `entry.txt` — the one-line roast as plain text.
- `main.py` — deterministic printer/copier for automated grading.
- `LICENSE` — MIT license.

## License

MIT. See [LICENSE](LICENSE).
