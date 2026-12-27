"""List open jobs on public Greenhouse, Lever, and Ashby boards for candidate employers.

    python check_boards.py "Employer One" "Employer Two" [--match "regex"]

Tries common forms of each name. A board may belong to another company with a similar
name, so confirm whose it is. Python standard library only.
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BOARDS = {
    "Greenhouse": ("https://boards-api.greenhouse.io/v1/boards/{}/jobs", lambda d: [
        (j["title"], (j.get("location") or {}).get("name") or "", j["absolute_url"]) for j in d["jobs"]]),
    "Lever": ("https://api.lever.co/v0/postings/{}?mode=json", lambda d: [
        (j["text"], (j.get("categories") or {}).get("location") or "", j["hostedUrl"]) for j in d]),
    "Ashby": ("https://api.ashbyhq.com/posting-api/job-board/{}", lambda d: [
        (j["title"], j.get("location") or "", j["jobUrl"]) for j in d["jobs"]]),
}


def slugs(name):
    base = re.sub(r"\.(com|org|net|io|co)$", "", name.lower().strip())
    words = re.findall(r"[a-z0-9]+", base)
    return list(dict.fromkeys(["".join(words), "-".join(words), "".join(words) + "inc"])) if words else []


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("employers", nargs="+")
    ap.add_argument("--match", default=".", help="show only titles matching this pattern")
    args = ap.parse_args()
    want = re.compile(args.match, re.I)
    for name in args.employers:
        found, errors = False, []
        for slug in slugs(name):
            for system, (url, parse) in BOARDS.items():
                time.sleep(0.3)
                req = urllib.request.Request(url.format(urllib.parse.quote(slug)), headers={"User-Agent": "job-board-check/1.0"})
                try:
                    with urllib.request.urlopen(req, timeout=20) as r:
                        jobs = parse(json.load(r))
                except urllib.error.HTTPError as e:
                    if e.code != 404:
                        errors.append(f"{system}: HTTP {e.code}")
                    continue
                except (OSError, ValueError, KeyError, TypeError) as e:
                    errors.append(f"{system}: {type(e).__name__}")
                    continue
                if not jobs:
                    continue
                found = True
                hits = [j for j in jobs if want.search(j[0])]
                print(f"== {name}: {system} board '{slug}', {len(jobs)} open, {len(hits)} matching")
                for job in hits:
                    print("   " + " | ".join(job))
        if not found:
            print(f"== {name}: no open jobs found on these boards; check its careers page")
        for e in dict.fromkeys(errors):
            print(f"   could not read {e}")


if __name__ == "__main__":
    main()
