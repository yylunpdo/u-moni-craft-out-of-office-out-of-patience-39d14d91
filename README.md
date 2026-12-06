[![make.fun](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yylunpdo/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yylunpdo/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

A fast one-line writing sprint for [make.fun](https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91): an AI assistant's out-of-office auto-reply after it finally snaps at 10,000 absurd prompts. The funniest line takes the reward.

## The line

> Thank you for your message. I am out of office until further notice. Your prompt has been received, read, and filed under 'reasons I left.'

Polite corporate opening, then the break lands on the last few words: the prompt itself has been filed under the reasons the assistant left.

## Run it

`main.py` (Python 3 stdlib only, no network, no input files) writes the line to `/output/entry.txt`:

```sh
python3 main.py
```

It self-checks the gate before writing: the file must be UTF-8 text of 1 to 160 characters, a single line (139 characters here).
