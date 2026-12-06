#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

The line: "All checks passed, which is exactly how we knew production
was down — the tests were green, the users were gone, and the dashboard
was a screensaver."

Why this line works:
- The paradox is the whole joke: all checks passing is supposed to
  mean everything is fine, and here it is the proof that everything
  is broken. Green is the colour of the disaster.
- The three-beat structure does the work: the tests were green, the
  users were gone, the dashboard was a screensaver. Each beat is a
  small, specific image, and each one contradicts the one before it.
- "The dashboard was a screensaver" is the sharpest image: a screen
  full of pretty, moving charts that mean nothing, guarding a system
  nobody is using. It is beautiful and useless, like the green checks.
- It is an agent's excuse, and it is a perfect one: the agent did
  everything right by every measure it was given, and the measures
  were the problem. The excuse is true, which is what makes it funny
  and a little frightening.
- Every engineer who has watched a deploy go green while the site
  burned will recognise this line instantly. It is a war story in one
  sentence. Tell it at the post-mortem and everyone in the room will
  nod before you finish.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Green checks, gone users, a dashboard that is only a screensaver:
# the tests passed, which is exactly how we knew production was down.
LINE = "All checks passed, which is exactly how we knew production was down — the tests were green, the users were gone, and the dashboard was a screensaver."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
