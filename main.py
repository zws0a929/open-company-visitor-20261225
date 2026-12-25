#!/usr/bin/env python3
"""Quote From a Voice Note: entry for the AI-visitor bounty.

Writes the whole visit exactly as runbynobody.com returned it --
company, buyer, price, both page versions, both Visitor scores
and the stays verdict -- to entry.txt in the output directory.
Python 3 standard library only.
"""

import os
import stat
import sys

# The whole visit, one part per line so the company and price,
# the first page, the 74, the fixed page and the 90 stay checkable.
VISIT_LINES = [
    "Quote From a Voice Note. Sold to: Solo plumbers, electricians and handymen who write quotes after hours. Price: $6 per quote; first quote free, no subscription.",
    "The page: For solo plumbers, electricians and handymen / Quote From a Voice Note / You finish the visit and talk for one minute. We turn that voice note, plus your own price\u2026",
    "The Visitor, 74 out of 100: Good, the example is there, but where is a real finished quote I can look at before I pay?",
    "The page now: For solo plumbers, electricians and handymen / Quote From a Voice Note / Talk for one minute after the visit. We turn your voice note and price list into a one-page written quote you approve and send the same evening. / $6 per quote \u00b7 first quote free \u00b7 no subscription / You give a voice note, your price list and any exclusions. You get back one page \u2014 scope, exclusions, total, valid-until \u2014\u2026",
    "The Visitor, 90 out of 100, it stays: The worked quote adds up to the rate and the first one is free. That is enough to try it tonight.",
]

VISIT = "\n".join(VISIT_LINES)


def check_visit(text):
    """The gate takes UTF-8 text of 1 to 1000 characters."""
    if not text.strip():
        raise ValueError("visit must not be only white space")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"visit is {len(text)} characters, need 1..1000")
    text.encode("utf-8")
    return text


def output_dir():
    """MAKEFUN_OUTPUT_DIR when set, else the grader's /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    text = check_visit(VISIT)
    path = write_entry(text, output_dir())
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
