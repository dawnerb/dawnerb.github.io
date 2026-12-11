#!/usr/bin/env python3
"""
Refresh assets/data/directory.json from the published "Published Roster" Google Sheet
(the sheet that is auto-populated from the CGCA roster), for the Directory page.

Runs hourly via .github/workflows/update-events.yml ("Update site data"), or by hand:
    python3 tools/update_directory.py             # download the sheet
    python3 tools/update_directory.py roster.csv  # read a saved CSV export (testing)
Uses only the Python standard library.
"""
import csv, io, json, os, re, sys, urllib.request
from datetime import datetime, timezone

CSV_URL = ("https://docs.google.com/spreadsheet/pub?key=0ApefS6gp5sU-dE9OY2l1MFFXQzBUUU5YWDk2S3RTZ0E"
           "&single=true&gid=2&output=csv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "directory.json")
MIN_PEOPLE = 10  # refuse to overwrite good data if the sheet comes back (nearly) empty or changes shape


def parse(text):
    rows = list(csv.reader(io.StringIO(text)))
    # The sheet starts with a "DO NOT EDIT" note; the header row is the one that names the columns.
    start = next(i for i, r in enumerate(rows) if r and r[0].strip().lower().startswith("last name"))
    header = [h.strip().lower() for h in rows[start]]
    col = {name: header.index(name) for name in ("last name", "first name", "title", "office", "email")}
    people = []
    for r in rows[start + 1:]:
        r = r + [""] * (len(header) - len(r))
        last, first = r[col["last name"]].strip(), r[col["first name"]].strip()
        if not (last or first):
            continue
        office = r[col["office"]].strip()
        if office in ("", "0"):
            office = ""
        elif re.fullmatch(r"\d{3,4}[A-Za-z]?", office):
            office = "KIRC " + office  # bare numbers are rooms in the Kenwood Interdisciplinary Research Complex
        email = r[col["email"]].strip()
        if email and "@" not in email:
            email += "@uwm.edu"  # the roster lists UWM usernames
        people.append({"last": last, "first": first, "title": r[col["title"]].strip(), "office": office, "email": email})
    return people


def main(source=None):
    text = open(source, encoding="utf-8").read() if source else \
        urllib.request.urlopen(CSV_URL, timeout=30).read().decode("utf-8")
    people = parse(text)
    if len(people) < MIN_PEOPLE:
        sys.exit(f"Only {len(people)} people found in the roster; leaving {OUT} untouched.")
    try:
        if json.load(open(OUT, encoding="utf-8")).get("people") == people:
            print(f"no change ({len(people)} people)")
            return
    except (OSError, ValueError):
        pass
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT + ".tmp", "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "people": people},
                  f, ensure_ascii=False, indent=1)
    os.replace(OUT + ".tmp", OUT)
    print(f"wrote {len(people)} people to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
