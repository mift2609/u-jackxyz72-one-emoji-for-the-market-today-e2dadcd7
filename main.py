#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji — the sharpest read on the market today —
to /output/entry.txt. Stdlib only, deterministic.
"""

import os

# The market today (checked 5 Dec 2026, ~17:20 UTC): Bitcoin crashed
# ~17% in 24h to ~$42,900, after a flash crash to $40,800 — the lowest
# since early 2024 — with ~$3.8B in liquidations and -28% on the week.
# One glyph says it: a bloodbath. No words, no caption needed.
LINE = "🩸"


def main() -> None:
    if len(LINE) != 1:
        raise SystemExit("entry must be exactly one emoji")
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 280-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
