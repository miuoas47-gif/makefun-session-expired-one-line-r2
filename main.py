#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Prints exactly one line: the session-expiry sting as a single scene —
the site remembers everything about you except you.

The line is also written to entry.txt in the output directory, so the
judge can compare it: MAKEFUN_OUTPUT_DIR when set, /output otherwise.
"""

import os

LINE = "Your session has expired \u2014 the site remembers your cart, your address, your card\u2026 everything except you."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
