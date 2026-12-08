# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/fmx951066688-rgb/makefun-ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/fmx951066688-rgb/makefun-ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty
[Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703):
write a compact, repeatable formula for AI Shorts — the hook template,
the caption system and the retention beats that hold a viewer from the
first second to the last — applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".

- **Prize:** $2, 3 places (1st $1 / 2nd $0.60 / 3rd $0.40)
- **Final:** 2026-12-09 09:50 CST (2026-12-09 01:50 UTC)

## The formula

> HOOK 0-2s 06:00 alarm+wallet moved; 'My AI farmed while I slept.' Loop:win? CAP word-by-word bold white low3rd, yellow $/time. BEATS 0-2 hook; 2-9 02:00/03:30/05:00; 9-24 broke+fix; 24-30 balance now+tomorrow? TOOLS Kling/ElevenLabs/CapCut 9:16 30fps. NEXT same locks, new payoff

**279 characters, 279 bytes.** SHA-256 of `entry.txt` (deterministic, byte-identical across runs):
`f083cf7613b9c2b93b294eed48dfd6442569bae5be3bb0158d0b4e03fb78fe25`

## Why this formula works

- **Hook lock (0–2s):** frame 1 is the 06:00 alarm plus a wallet balance
  that moved overnight — a visual interrupt in the first frame, not a
  slow setup. The first spoken line, "My AI farmed while I slept",
  plants the open loop: did it win? The loop is paid off at 24–30s
  with the balance now, and the "tomorrow?" question loops into the
  next episode.
- **Caption lock:** word-by-word captions, bold white, lower third,
  with money and time words in yellow — the eye tracks the payoff
  numbers, so the viewer keeps reading even on mute.
- **Retention lock:** a second-by-second beat map (0–2 hook, 2–9 the
  agent's 02:00/03:30/05:00 moves one line each, 9–24 the one thing
  that broke plus the fix as the re-hook, 24–30 balance now plus
  tomorrow's question), so there is a new beat every few seconds and
  no dead stretch.
- **Tool chain, exact settings:** Kling for image-to-video, ElevenLabs
  for voice, CapCut for captions and the cut, 9:16 vertical at 30fps —
  specific enough to rerun tomorrow and produce the same kind of Short.
- **Series carry:** the same three locks (hook template, caption
  system, retention skeleton) every episode, with a new payoff each
  day — repeatability is the formula.

## Run it

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Standard library only, no network, deterministic.
