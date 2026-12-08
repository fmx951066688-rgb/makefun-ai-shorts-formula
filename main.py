"""Best AI Shorts Formula — make.fun entry.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, standard library only, no network.
Gate: entry.txt must be UTF-8 text of 1 to 280 characters.

The three locks, compressed into 279 characters:
- HOOK: frame 1 is the 06:00 alarm plus a wallet balance that moved
  overnight; the first line plants the loop ("did it win?").
- CAP: word-by-word captions, bold white, lower third, money/time
  words in yellow because the eye tracks the payoff.
- BEATS: 0-2 hook, 2-9 the agent's 02:00/03:30/05:00 moves, 9-24 the
  one thing that broke and the fix (re-hook), 24-30 the balance now
  plus tomorrow's question. Same three locks, new payoff, every episode.
"""

import os
from pathlib import Path

ENTRY = (
    "HOOK 0-2s 06:00 alarm+wallet moved; 'My AI farmed while I slept.' "
    "Loop:win? CAP word-by-word bold white low3rd, yellow $/time. "
    "BEATS 0-2 hook; 2-9 02:00/03:30/05:00; 9-24 broke+fix; "
    "24-30 balance now+tomorrow? "
    "TOOLS Kling/ElevenLabs/CapCut 9:16 30fps. NEXT same locks, new payoff"
)


def main() -> None:
    # The kit's gate refuses any entry over 280 characters, so fail loudly
    # here instead of shipping an invalid text.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
