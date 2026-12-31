"""Read-only structural checks for one Literature Deep Reading output pair."""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

FINDING = "[Authors' findings]"
AUTHOR = "[Authors' interpretation]"
INFERENCE = "[AI inference]"
PENDING = "[Unverified]"
LABELS = (FINDING, AUTHOR, INFERENCE, PENDING)
ENTRY = re.compile(r"^- (E[1-9][0-9]*) (\[[^\]]+\]) (.+)$")
PAGE = re.compile(r"\bPDF p\.\s*[1-9][0-9]*\b")
REF = re.compile(r"(?<![A-Za-z0-9])E[1-9][0-9]*(?![A-Za-z0-9])")


def width(text):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1
               for c in text if not unicodedata.combining(c))


def read(path):
    return [s.strip() for s in path.read_text(encoding="utf-8-sig").splitlines()
            if s.strip()]


def check(folder):
    deep = read(folder / "deep-reading.md")
    card = read(folder / "conclusion-card.md")
    errors = []
    if not deep or not deep[0].startswith("# ") or sum(
            s.startswith("## ") for s in deep) != 4:
        errors.append("Notes need a title and four sections.")
    for line in deep + card:
        if "{{" in line or "}}" in line or "\ufffd" in line:
            errors.append(f"Unresolved placeholder or encoding error: {line[:50]}")
        if sum(line.count(tag) for tag in LABELS) > 1:
            errors.append(f"Separate claims with different labels: {line[:50]}")
        if line.startswith("- [") and not line.startswith(tuple("- " + t + " " for t in LABELS)):
            errors.append(f"Unknown claim label: {line[:50]}")

    entries = {}
    for line in deep:
        match = ENTRY.fullmatch(line)
        if not match:
            if re.match(r"^- E\d", line):
                errors.append(f"Malformed evidence entry: {line[:50]}")
            continue
        key, tag, body = match.groups()
        if key in entries:
            errors.append(f"Repeated evidence ID: {key}")
        entries[key] = line
        if tag not in (FINDING, AUTHOR, PENDING):
            errors.append(f"{key}: invalid evidence label {tag}")
        parts = body.split(" | ")
        if len(parts) != 3 or not all(p.strip() for p in parts):
            errors.append(f"{key}: expected conditions | result | locator")
            continue
        locator = parts[-1].split(" · ")
        if (len(locator) < 3 or not all(p.strip() for p in locator)
                or not re.search(r"§\s*\S", locator[1])):
            errors.append(f"{key}: expected source · §section · panel/table/paragraph")
        if tag != PENDING and not PAGE.search(locator[0]):
            errors.append(f"{key}: supply the original PDF page or use {PENDING}")
    if not entries:
        errors.append("No evidence entries in notes.")
    for line in deep:
        if line.startswith("- ["):
            for key in REF.findall(line):
                if key not in entries:
                    errors.append(f"Unknown evidence ID in analysis: {key}")

    if width("".join(card)) > 960:
        errors.append("Card exceeds 960 width units.")
    if not (5 <= len(card) <= 7 and card[0].startswith("# ")
            and all(s.startswith("- ") for s in card[1:])):
        return errors + ["Card needs a question title, 1-3 evidence lines and 3 closing bullets."]

    selected = set()
    for line in card[1:-3]:
        match = ENTRY.fullmatch(line)
        if not match or entries.get(match[1]) != line:
            errors.append(f"Card entry differs from notes: {line[:50]}")
        elif match[1] in selected:
            errors.append(f"Repeated card entry: {match[1]}")
        else:
            selected.add(match[1])
    for line in card[-3:]:
        refs = set(REF.findall(line))
        if not refs or not refs <= entries.keys():
            errors.append(f"Missing or unknown E reference: {line[:50]}")
    for line in card[-2:]:
        if not line.startswith(tuple("- " + t + " " for t in (INFERENCE, AUTHOR, PENDING))):
            errors.append(f"Label the limitation and strength: {line[:50]}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    try:
        errors = check(parser.parse_args().folder)
    except (OSError, UnicodeError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Structure and card excerpts match. Verify claims against the source manually.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
