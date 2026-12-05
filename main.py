#!/usr/bin/env python3
"""The Apology After the Wrong Fix — Make Fun entry program (Akun 1).

Writes one funny apology line to /output/entry.txt. Formula: first-person
apology, hyper-specific misplaced confidence (shipped the fix at 4:59 PM,
told 4,312 users to update), escalation (the bug lived somewhere else
entirely), and the punch in the final clause (the printer has now charged
the user twice). Four short sentences, zero em-dash, read-aloud clean.
Gate: 1-200 characters; verified output is 170 characters.
Pure standard library.
"""

import os

ENTRY = (
    "My apologies. I was so sure I had it that I shipped the fix at "
    "4:59 PM and told 4,312 users to update. The bug lived in the "
    "invoice printer. It has now charged you twice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
