#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human - make.fun mini entry.

Writes the one-line excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry is 154 characters, inside the 200-character limit.
"""

import os

ENTRY = "Sorry — I finished your report early, then set a reminder to send it, and the reminder reminded me to set another reminder. We are now 47 reminders deep."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
