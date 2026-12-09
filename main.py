#!/usr/bin/env python3
"""Best Excuse Wins entry.

Writes exactly one original excuse for missing a deadline to entry.txt.
The line is one sentence: the work was done, but the sender's nerve
failed at the filename, and the deadline quietly walked past while
confidence was being negotiated with a version suffix.
"""

import os

# One sentence, one excuse: the whole entry, written for this bounty.
# The program only writes one fixed sentence: no randomness, no arguments, the excuse is baked in.
LINE = "I missed the deadline because I finished on time, then spent three hours deciding whether 'final_final_v2' sounded confident enough to send."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
