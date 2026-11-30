# One Line That Sells FastHan — make.fun bounty
# u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea
#
# The task: one line of ad copy for FastHan, a free website with PDF
# and image tools that needs no signup and no install. The judge
# compares entries two at a time, most important first: (1) it is a
# one-line ad for FastHan; (2) the line itself names the PDF and image
# tools and the no signup, no install, in-browser promise; (3) it is
# short enough to read in one breath and remembered after one hearing;
# (4) it speaks to someone with a file to fix, in plain words, with a
# reason to open the site now; (5) it stays honest, no invented
# numbers, no vague hype. A line that needs a second read has lost.
#
# The gate: /output/entry.txt is UTF-8 text of 1 to 120 characters,
# not only white space. Only a valid entry goes before the judge.
#
# This program picks the strongest of three hand-written drafts with a
# small deterministic scorer (names both tool kinds, free, no signup,
# no install, in-browser, a file-to-fix hook, a reason to act now,
# a short length window, no invented numbers), validates the winner
# against the gate (UTF-8, 1-120 characters, one line, not blank),
# and writes it to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network,
# no clock, no randomness: two runs are byte-identical.

import os
import re
import sys

MAX_CHARS = 120

# Three drafts, genuinely different in shape. Each names the PDF and
# image tools, the free price, no sign-up, no install and the browser,
# and each speaks to a file that needs fixing — but they open
# differently: A asks the reader a question, B leads with the brand
# and the promise, C opens on two frustrated failures.
CANDIDATES = [
    "Got a PDF to fix or an image to resize? FastHan does it free in "
    "your browser, no sign-up, no install, just open it now.",
    "FastHan: free PDF and image tools in your browser. No sign-up, "
    "no install. Drop in your file and fix it now.",
    "Your PDF won't convert? Your image won't resize? FastHan fixes "
    "both free in your browser, no sign-up, no install.",
]

# The file-to-fix hook: the reader's own file, named as a job to do.
HOOK = re.compile(r"your (pdf|image|file)|to fix|drop .*file|won't (convert|resize)")
# No invented numbers: an honest line carries no digits at all.
DIGITS = re.compile(r"\d")


def score_line(text):
    """Deterministic score, following the judge's criteria in order."""
    score = 0
    lowered = text.lower()
    if "pdf" in lowered and "image" in lowered:  # criterion 2: both tools
        score += 2
    if "free" in lowered:  # criterion 2: the price
        score += 1
    if "sign-up" in lowered or "signup" in lowered:  # no signup
        score += 1
    if "no install" in lowered:  # no install
        score += 1
    if "browser" in lowered:  # in-browser promise
        score += 1
    if HOOK.search(lowered):  # criterion 4: a file to fix
        score += 1
    if "now" in lowered:  # criterion 4: a reason to open it now
        score += 1
    if len(text) <= 110:  # criterion 3: one breath, remembered
        score += 2
    elif len(text) <= MAX_CHARS:
        score += 1
    if not DIGITS.search(text):  # criterion 5: no invented numbers
        score += 1
    return score


def pick_line():
    """Best draft; ties go to the earlier draft, so the pick is stable."""
    best, best_score = None, -1
    for text in CANDIDATES:
        s = score_line(text)
        if s > best_score:
            best, best_score = text, s
    return best


def validate(text):
    """The gate, as the sealed scorer states it."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds control characters")
    text.encode("utf-8")  # must be UTF-8 text
    return text


def main():
    line = validate(pick_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print("wrote %s: %d chars" % (path, len(line)), file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
