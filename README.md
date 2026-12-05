[![make.fun competition](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/vickyair1/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/vickyair1/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

# One Line on Next Week: Bitcoin and AI Agents

Entry for [make.fun's **One Line on Next Week: Bitcoin and AI Agents** bounty](https://make.fun/c/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e). A deterministic Python program writes a single prediction sentence to `/output/entry.txt`.

The line:

> Next week an AI agent will buy $2 million of Bitcoin at $138,000, watch it fall 9%, and rebrand itself as a long-term investor before lunch.

It commits to four falsifiable specifics — a $2 million buy, a $138,000 entry, a 9% fall, all before lunch — then lands the deadpan reversal in the last words: the agent does not cut the loss, it rebrands it as conviction. 140 characters, exactly one sentence, naming next week, an AI agent, and Bitcoin outright.

## Run

```sh
python3 main.py
```

This prints the line and writes the identical bytes (no trailing newline) to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write to a different folder for local testing. The program uses only the Python standard library, makes no network calls, and fails loudly if the line ever breaks a guard: length outside 1–280 characters, anything other than exactly one sentence, or a missing subject token ("Next week", "AI agent", "Bitcoin").
