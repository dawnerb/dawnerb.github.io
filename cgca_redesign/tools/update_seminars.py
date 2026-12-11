#!/usr/bin/env python3
"""
Refresh a JSON file of events from a public Google Calendar. By default: the CGCA seminar calendar
-> assets/data/seminars.json. The Astronomy Club uses the same script with --calendar/--out:
    python3 tools/update_seminars.py --calendar ne9qthekb1ql0g1vjn9q78d4us@group.calendar.google.com --out assets/data/astroclub.json

Runs hourly via .github/workflows/update-events.yml, or on a web server from cron, e.g.:
    0 * * * *  /usr/bin/python3 /path/to/site/tools/update_seminars.py

Requires:  pip install -r tools/requirements-events.txt
"""
import argparse, json, os, urllib.request
from datetime import datetime, date, timedelta, timezone

import icalendar, recurring_ical_events

SEMINAR_CALENDAR = "gdijegluevqt45fphbf6nie06o@group.calendar.google.com"
DEFAULT_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "seminars.json")
PAST_DAYS, FUTURE_DAYS = 120, 240


def iso(v):
    if isinstance(v, datetime):
        return (v if v.tzinfo else v.replace(tzinfo=timezone.utc)).isoformat()
    return v.isoformat()  # all-day date


def main(calendar=SEMINAR_CALENDAR, OUT=DEFAULT_OUT, source=None):
    ics_url = f"https://calendar.google.com/calendar/ical/{calendar.replace('@', '%40')}/public/basic.ics"
    raw = open(source, "rb").read() if source else urllib.request.urlopen(ics_url, timeout=30).read()
    cal = icalendar.Calendar.from_ical(raw)
    today = datetime.now(timezone.utc)
    events = []
    for ev in recurring_ical_events.of(cal).between(today - timedelta(days=PAST_DAYS), today + timedelta(days=FUTURE_DAYS)):
        if str(ev.get("STATUS", "")).upper() == "CANCELLED":
            continue
        start = ev.decoded("DTSTART")
        end = ev.decoded("DTEND") if ev.get("DTEND") else None
        events.append({
            "summary": str(ev.get("SUMMARY", "")),
            "description": str(ev.get("DESCRIPTION", "")),
            "location": str(ev.get("LOCATION", "")),
            "start": iso(start),
            "end": iso(end) if end else None,
            "allDay": isinstance(start, date) and not isinstance(start, datetime),
        })
    events.sort(key=lambda e: e["start"])
    # Leave the file alone when nothing changed, so scheduled runs (cron or GitHub Actions) don't create empty updates
    try:
        if json.load(open(OUT)).get("events") == events:
            print(f"no change ({len(events)} events)")
            return
    except (OSError, ValueError):
        pass
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"updated": today.isoformat(timespec="seconds"), "events": events}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, OUT)  # never leave a half-written file in place
    print(f"wrote {len(events)} events to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--calendar", default=SEMINAR_CALENDAR, help="Google Calendar ID (default: CGCA seminars)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="JSON file to write (default: assets/data/seminars.json)")
    ap.add_argument("source", nargs="?", help="read a saved .ics file instead of downloading (for testing)")
    a = ap.parse_args()
    main(a.calendar, a.out, a.source)
