# 72-Point Bold

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/ponorogo/printer-jam-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/ponorogo/printer-jam-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

A one-line entry for the make.fun bounty "The Funniest One-Line Excuse
Your Printer Gave for Jamming Again": the printer defends itself with
an escalating list of jobs it survived, then names the one page it
refused to print. The program validates the line (exactly one line,
1–160 characters, at most 140 bytes, no wrapping quotation marks) and
writes it to `entry.txt` in the output directory.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt`. Without `MAKEFUN_OUTPUT_DIR`, the program
writes to `/output/entry.txt`, as the grader expects.
