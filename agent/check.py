"""Two checks for an ERC pre-review. Python standard library only.

  python check.py quotes  report.md draft1.txt [draft2.txt ...]
  python check.py numbers draft1.txt [draft2.txt ...]

quotes   every quotation on a "Quote:" line of the report must be in the draft
numbers  the timing of each work package, and words that go with more than one number in the draft ("participants": 3,000 and 2,400)
"""
import difflib
import os
import re
import sys
import unicodedata
from collections import defaultdict


def read(path):
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return f.read()


def flat(text):
    """Ignore what conversion changes: line breaks, hyphenation, quote marks, dashes, markdown."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"(\w)[-\u00ad]\s*\n\s*(\w)", r"\1\2", text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"[\u2018-\u201f\u00ab\u00bb\"']", "", text)
    text = re.sub(r"[\u2010-\u2015\u2212-]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


QUOTED = re.compile(r"[\u201c\u201e\u00ab]([^\u201c\u201d\u201e\u00ab\u00bb]+)[\u201c\u201d\u00bb]|\"([^\"\n]+)\"")


def pieces(text):
    """Quoted passages in the text, split at ellipses."""
    out = []
    for a, b in QUOTED.findall(text):
        out += [p.strip(" ,.;:") for p in re.split(r"\[?(?:\u2026|\.\.\.)\]?", a or b)]
    return [p for p in out if p]


def check_quotes(report, drafts):
    text, draft = read(report), flat("\n".join(read(d) for d in drafts))
    words = draft.split()
    lines = re.findall(r"^\W*Quote(?:\(s\))?\W*:(.*?)(?=^\s*[-*]\s*\**[A-Z][\w /-]*\**:|^#|\Z)", text, re.S | re.M)
    checked, bad = [], 0
    for line in lines:
        found = pieces(line)
        checked += found
        if not found:
            bad += 1
            print("NOT CHECKED, no quotation marks found:", line.strip(" *\n")[:100], "\n")
        for q in found:
            f = flat(q)
            if f in draft:
                continue
            bad += 1
            n = len(f.split())
            windows = [" ".join(words[i:i + n]) for i in range(0, max(1, len(words) - n), max(1, n // 4))]
            near = difflib.get_close_matches(f, windows, 1, 0.5)
            print("NOT IN THE DRAFT:", q)
            print("   closest text :", near[0] if near else "nothing similar", "\n")
    others = {p for p in pieces(text) if len(p.split()) >= 3 and p not in checked}
    missing = sorted(p for p in others if flat(p) not in draft)
    if lines:
        print(f"{len(lines)} Quote lines, {bad} problems.")
    print(f"Other quoted passages: {len(others)}, not in the draft: {len(missing)}")
    if missing:
        print("Fine if they quote the ERC or the prompt, otherwise correct them:")
        for p in missing:
            print("  -", p)
    if not lines and not others:
        print("Nothing to check in this report.")
        return 1
    return 1 if bad or (missing and not lines) else 0


SMALL = set("a an and are as at be by for from in into is it its of on or over per than that the to "
            "was were which will with about around only each all across".split())
NUMBER = re.compile(
    r"(?<![\w.])[\u20ac$\u00a3]?\d[\d,.\u00a0\u202f]*\d?\s?%?"
    r"|\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b", re.I)


def singular(word):
    word = word.lower()
    if word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if word.endswith("s") and not word.endswith("ss") else word


def list_numbers(drafts):
    print("== timing of work packages")
    timing = re.compile(r"\bM\d{1,2}\b|\bmonths?\s+\d+|\byears?\s+\d", re.I)
    for d in drafts:
        for i, line in enumerate(read(d).splitlines(), 1):
            for m in re.finditer(r"\b(?:WP|Work Package)\s?\d", line):
                near = line[m.start():m.start() + 130]
                if timing.search(near):
                    print(f"  {os.path.basename(d)}:{i:<5} {near}")
    groups = defaultdict(list)
    for d in drafts:
        for i, line in enumerate(read(d).splitlines(), 1):
            for m in NUMBER.finditer(line):
                value = m.group().strip(" ,.")
                if re.fullmatch(r"(?:19|20)\d\d", value):
                    continue
                after = re.split(r"[.;:|()]\s", line[m.end():m.end() + 45])[0]
                words = [w for w in re.findall(r"[A-Za-z]{3,}", after) if w.lower() not in SMALL]
                where = f"{os.path.basename(d)}:{i}"
                context = line[max(0, m.start() - 45):m.end() + 55].strip()
                for w in {singular(w) for w in words[:2]} or {"(no word after it)"}:
                    groups[w].append((value, where, context))
    # A word is worth a look only if it goes with more than one value.
    for w in sorted(groups):
        if len({v.lower() for v, _, _ in groups[w]}) > 1 and w != "(no word after it)":
            print(f"\n== {w}")
            for value, where, context in groups[w]:
                print(f"  {value:>11}  {where:<18} {context}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "quotes":
        sys.exit(check_quotes(args[1], args[2:]))
    if len(args) >= 2 and args[0] == "numbers":
        sys.exit(list_numbers(args[1:]))
    sys.exit(__doc__)
