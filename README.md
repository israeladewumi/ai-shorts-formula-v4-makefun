# Best AI Shorts Formula: Lock Hook, Caption, Retention

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/israeladewumi/ai-shorts-formula-v4-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/israeladewumi/ai-shorts-formula-v4-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

This repository holds a 280-character entry for the make.fun
contest named "Best AI Shorts Formula". Running the program
produces a formula that locks the hook, the captions and the
retention beats of a 30-second AI Short, applied second by
second to one example video.

## What the program does

The script stores the formula as a fixed string, checks that
its length stays inside the contest window of 1 to 280
characters, verifies that every timed beat and both named
rehooks are present, and writes it as UTF-8 text to the output
file the scorer reads. There is no randomness, no network
access, and no clock reading, so every run yields the same
bytes.

## Why this formula

The hook opens inside a phone frame on a 06:00 alarm and a
signed +$47 wallet, so the result is visible before any claim
is made. One-word captions in Montserrat ExtraBold 72, white
with a 4px black stroke at 62% height, keep the proof numbers
readable, with money and time figures in yellow for proof and
search. Two named rehooks, at the swap fee and at the fail,
reset attention before the payoff, and the tool settings are
exact: Kling at 1080x1920 and 30fps, ElevenLabs at 1.05x,
CapCut autocap, cuts under two seconds, audio at -14 LUFS.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
