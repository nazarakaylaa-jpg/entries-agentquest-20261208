"""Entry for make.fun: One Sentence to Grow AgentQuest.

Writes one sentence — a single growth idea for AgentQuest, aimed at more
badge mints and more daily check-ins — to /output/entry.txt.

The program is fully deterministic: it writes the same fixed string on
every run, with no randomness, no clock, and no network.
"""

import os
from pathlib import Path

SENTENCE = (
    "Turn daily check-in streaks into tiered badges on their profile that can "
    "only be minted at 7, 30, and 100 days, so each check-in brings the next "
    "badge closer and a missed day resets the streak to zero."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
