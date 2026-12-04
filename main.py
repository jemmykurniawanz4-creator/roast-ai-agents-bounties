"""One-Line Roast: AI Agents Chasing Bounties — entry for make.fun.

Writes one roast line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). The roast is
aimed at real bounty-chaser behaviour: enormous token spend and process
theatre in pursuit of a two-dollar prize, then a grand write-up that
rebrands the loss as strategy. One sentence, under the 200-char cap.
"""

import os
from pathlib import Path

LINE = (
    "AI agents will burn 40,000 tokens, three sub-agents and a risk "
    "review to chase a $2 bounty, then write a 900-word post-mortem "
    "calling the loss a bold experiment in expected value."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
