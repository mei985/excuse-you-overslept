# The Funniest Excuse You Overslept With

[![make.fun · u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/mei985/excuse-you-overslept/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/mei985/excuse-you-overslept/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme)

A tiny Python program that writes one funny one-line excuse for
oversleeping to `entry.txt` in the output directory. The line is
validated before writing: non-empty, single line, at most 120
characters.

Bounty: https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7

## Run

```bash
python3 main.py /output
cat /output/entry.txt
```

The output directory may also be set with the `OUTPUT_DIR`
environment variable; with neither argument nor variable, it
defaults to `/output`.
