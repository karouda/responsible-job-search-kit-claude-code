"""Mechanical style checks for resumes, cover letters, and other application writing.

    python style_check.py <file> [<file> ...] [--current-job] [--no-serial]

Reads .md, .txt, and .docx (tracked deletions are skipped). Prints one line per finding.
Findings marked (check) are guesses: confirm each one before changing anything.
--current-job  don't flag present-tense bullets
--no-serial    don't look for a missing serial comma
Python standard library only.
"""
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NUM = r"\$?\d{1,3}(?:,\d{3})*(?:\.\d+)?[KkMB%+]?"
WORD = r"(?!(?:and|or|plus|then|but)\b)[\w$~][\w/+.’'~$-]*"
ITEM = rf"{WORD}(?: {WORD}){{0,2}}"
# (name, pattern, message, certain?)
RULES = [
    ("RANGE", re.compile(rf"(?<![\w.,/-])(?:(?:19|20)\d\d|{NUM})-(?:(?:19|20)\d\d|{NUM})(?![\w/-])"),
     "hyphen in a number range; use an en dash (–)", True),
    ("DASH", re.compile(r"\S - \S|(?<!-)--(?!-)"), "hyphen used as a dash; use an em dash (—), or an en dash (–) in a range", True),
    ("LATIN", re.compile(r"(?<!\()\b(?:e\.g\.|i\.e\.|etc\.)(?![^()]*\))"), "Latin abbreviation in a sentence; write it out", False),
    ("AND/OR", re.compile(r"\band/or\b", re.I), "avoid and/or; choose one or reword", False),
    ("WORDY", re.compile(r"\b(?:utiliz(?:e|ed|es|ing)|in order to|responsible for|duties included|helped to|a lot of|very|really|various)\b", re.I),
     "wordy or vague", False),
    ("AMPERSAND", re.compile(r" & "), "ampersand; use 'and' unless it's part of a name or official title", False),
    ("SERIAL", re.compile(rf"\b{ITEM}, {ITEM} (?:and|or) {ITEM}(?=[.,;:)]|$)"), "possible missing serial comma", False),
    ("NUM-START", re.compile(r"(?:^\s*(?:[-*•]\s+)?|[.!?]\s+)\d[\d,.]*\+?\s+[a-z]"), "starts with a numeral; reword", False),
    ("SPACING", re.compile(r"\S {2,}\S|\w +[,;:.](?![\w.])"), "extra space", True),
    ("PLACEHOLDER", re.compile(r"\[[A-Z][A-Z0-9 :,–-]{2,}\]"), "leftover template placeholder", True),
]
DOCX_RULES = [
    ("QUOTES", re.compile(r"[\"']"), "straight quotation mark or apostrophe; use a curly one", True),
    ("UNIT", re.compile(r"\b\d[\d,.]*\+? (?:seconds?|minutes?|hours?|days?|weeks?|months?|years?)\b"),
     "number can be split from its unit; use a no-break space", False),
]
PRESENT = re.compile(r"^\s*[-*•]\s+(?:Lead|Manage|Own|Build|Run|Drive|Oversee|Maintain|Develop|Support|Design|Direct|"
                     r"Coordinate|Implement|Serve|Handle|Teach|Provide|Train|Operate|Prepare|Assist|Create)s?\b")
NOT_PROSE = re.compile(r"https?://\S+|\]\([^)]*\)|`[^`]*`|\b\d{4}-\d{2}-\d{2}\b|\(?\d{3}\)?[ .-]\d{3}[.-]\d{4}")


def paragraphs(path):
    if path.suffix.lower() != ".docx":
        return path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for p in root.iter(W + "p"):
        text = "".join((e.text or "") if e.tag == W + "t" else "\t" if e.tag == W + "tab" else "\n" if e.tag == W + "br" else ""
                       for e in p.iter())
        out.append(("• " if p.find(f"{W}pPr/{W}numPr") is not None else "") + text)
    return out


def scan(path, current_job, serial):
    docx = path.suffix.lower() == ".docx"
    rules = [r for r in RULES + (DOCX_RULES if docx else []) if serial or r[0] != "SERIAL"]
    count, fenced = 0, False
    for n, line in enumerate(paragraphs(path), 1):
        if not docx and line.strip().startswith("```"):
            fenced = not fenced
        if fenced or not line.strip() or (not docx and re.match(r"\s*(\||```|<!--)", line)):
            continue
        text = NOT_PROSE.sub("X", line)
        hits = [(name, msg, sure, text[max(0, m.start() - 25):m.end() + 25].strip())
                for name, rx, msg, sure in rules for m in rx.finditer(text)]
        if not current_job and PRESENT.match(line):
            hits.append(("TENSE", "present-tense bullet; use past tense for a past job", False, line.strip()[:60]))
        for name, msg, sure, excerpt in hits:
            count += 1
            print(f"{path.name}:{n}: [{name}]{'' if sure else ' (check)'} {msg} | {excerpt}")
    return count


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    missing = [f for f in files if not f.exists()]
    for f in missing:
        print(f"{f}: not found")
    total = sum(scan(f, "--current-job" in argv, "--no-serial" not in argv) for f in files if f.exists())
    print(f"--- {total} finding(s) in {len(files) - len(missing)} file(s)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
