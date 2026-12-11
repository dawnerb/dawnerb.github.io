#!/usr/bin/env python3
"""
Refresh assets/data/coffeeshop.json from the Coffeeshop Astrophysics talks page
(https://coffee.cgca.uwm.edu/talks/), so CGCA pages can list their public talks.

Runs hourly via .github/workflows/update-events.yml, or by hand:
    python3 tools/update_coffeeshop.py            # fetch the live page
    python3 tools/update_coffeeshop.py page.html  # parse a saved copy (for testing)

Requires:  pip install -r tools/requirements-events.txt
"""
import json, os, re, sys, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup

URL = "https://coffee.cgca.uwm.edu/talks/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "coffeeshop.json")
TZ = ZoneInfo("America/Chicago")
MIN_TALKS = 3  # refuse to overwrite good data if the page layout changes and almost nothing parses


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def field(art, label):
    """Text after a '<span>Label:</span>' paragraph, plus the first link in it."""
    for p in art.find_all("p"):
        span = p.find("span")
        if span and clean(span.get_text()).rstrip(":").lower() == label.lower():
            span.extract()
            a = p.find("a")
            return clean(p.get_text()), (a["href"] if a and a.has_attr("href") else "")
    return "", ""


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    talks = []
    for art in soup.find_all("article"):
        head = art.find(["h2", "h3"])
        times = art.find_all("time")
        if not head or not times:
            continue
        stamp = times[0].get("datetime", "")
        m = re.match(r"(\d{4}-\d{2}-\d{2})[ T](\d{2}:\d{2})", stamp)
        if not m:
            continue
        # The page labels every date -0500; read the clock time as Milwaukee local time instead.
        start = datetime.strptime(f"{m[1]} {m[2]}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
        speakers, _ = field(art, "Speakers")
        venue, venue_url = field(art, "Venue")
        desc = art.find("div", class_=lambda c: c and "mt-2" in c and "text-sm" in c)
        video = next((a["href"] for a in art.find_all("a", href=True) if "youtu" in a["href"]), "")
        talks.append({
            "title": clean(head.get_text()),
            "speakers": speakers,
            "venue": venue,
            "venue_url": venue_url,
            "start": start.isoformat(),
            "description": clean(desc.get_text(" ")) if desc else "",
            "video": video,
            "dated": bool(clean(times[0].get_text())),  # undated entries are guest talks inside a combined event
        })

    # Fold undated guest talks into the dated event that shares their start time.
    events, by_start = [], {}
    for t in talks:
        if t["dated"]:
            t["parts"] = []
            events.append(t)
            by_start.setdefault(t["start"], t)
    for t in talks:
        if not t["dated"]:
            parent = by_start.get(t["start"])
            if parent:
                parent["parts"].append({"title": t["title"], "speakers": t["speakers"]})
            else:  # no parent found: keep it as its own entry
                t["parts"] = []
                events.append(t)
    for e in events:
        e.pop("dated", None)
    events.sort(key=lambda e: e["start"], reverse=True)
    return events


def main(source=None):
    if source:
        html = open(source, encoding="utf-8").read()
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "CGCA website updater (cgca-info@uwm.edu)"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    events = parse(html)
    if len(events) < MIN_TALKS:
        sys.exit(f"Only {len(events)} talks parsed; the page layout may have changed. Leaving {OUT} untouched.")
    try:
        if json.load(open(OUT)).get("events") == events:
            print(f"no change ({len(events)} talks)")
            return
    except (OSError, ValueError):
        pass
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"source": URL, "updated": datetime.now(TZ).isoformat(timespec="seconds"), "events": events},
                  f, ensure_ascii=False, indent=1)
    os.replace(tmp, OUT)
    print(f"wrote {len(events)} talks to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
