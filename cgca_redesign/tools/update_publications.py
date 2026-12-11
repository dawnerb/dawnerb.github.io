#!/usr/bin/env python3
"""
Refresh assets/data/publications.json with the last 12 months of papers in the CGCA ADS library
(https://ui.adsabs.harvard.edu/public-libraries/rPiNON1ZQjawuMxyDLfKTA).

Needs an ADS API token (free: ADS account -> Settings -> API Token) in the ADS_API_TOKEN
environment variable; on GitHub it comes from the repository secret of the same name.

Runs daily via .github/workflows/update-events.yml (the "Update site data" workflow), or by hand:
    ADS_API_TOKEN=... python3 tools/update_publications.py
    python3 tools/update_publications.py response.json   # parse a saved ADS search response (testing)
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import date, datetime, timezone

LIBRARY_ID = "rPiNON1ZQjawuMxyDLfKTA"
API = "https://api.adsabs.harvard.edu/v1"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "publications.json")
FIELDS = "bibcode,title,author,year,pubdate,pub,volume,page,doi,identifier,property,citation_count,doctype"
MONTHS = 12


def since():
    """First day of the month 12 months ago, as ADS wants it (YYYY-MM)."""
    t = date.today()
    y, m = t.year, t.month - MONTHS + 1
    while m < 1:
        y, m = y - 1, m + 12
    return f"{y:04d}-{m:02d}"


def call(url, token, data=None, content_type=None):
    req = urllib.request.Request(url, data=data, headers={"Authorization": f"Bearer {token}"})
    if content_type:
        req.add_header("Content-Type", content_type)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def fetch(token):
    """All papers in the library published since since(), newest first."""
    params = {"q": f"docs(library/{LIBRARY_ID})", "fq": f"pubdate:[{since()} TO 9999-12]",
              "fl": FIELDS, "sort": "date desc, bibcode desc", "rows": 2000, "start": 0}
    docs = []
    while True:
        res = call(f"{API}/search/query?{urllib.parse.urlencode(params)}", token)["response"]
        docs += res["docs"]
        params["start"] += len(res["docs"])
        if not res["docs"] or params["start"] >= res["numFound"]:
            return docs


def author_list(authors):
    last = [a.split(",")[0].strip() for a in authors or []]
    if not last:
        return ""
    if len(last) == 1:
        return last[0]
    if len(last) <= 5:
        return ", ".join(last[:-1]) + (", and " if len(last) > 2 else " and ") + last[-1]
    return ", ".join(last[:3]) + " et al."


def tidy(d):
    arxiv = next((i.split(":", 1)[1] for i in d.get("identifier", []) if i.lower().startswith("arxiv:")), "")
    page = (d.get("page") or [""])[0]
    return {
        "bibcode": d["bibcode"],
        "authors": author_list(d.get("author")),
        "year": d.get("year", ""),
        "pubdate": d.get("pubdate", ""),
        "title": (d.get("title") or [""])[0],
        "journal": d.get("pub", ""),
        "volume": d.get("volume", ""),
        "page": page,
        "doi": (d.get("doi") or [""])[0],
        "arxiv": arxiv,
        "refereed": "REFEREED" in (d.get("property") or []),
        "citations": d.get("citation_count"),
    }


def main(source=None):
    if source:
        docs = json.load(open(source))["response"]["docs"]
    else:
        token = os.environ.get("ADS_API_TOKEN", "").strip()
        if not token:
            sys.exit("ADS_API_TOKEN is not set; skipping publications.")
        docs = fetch(token)
    papers = [tidy(d) for d in docs]
    if not papers:
        sys.exit("ADS returned no papers; leaving publications.json untouched.")
    data = {"library": f"https://ui.adsabs.harvard.edu/public-libraries/{LIBRARY_ID}", "since": since(),
            "count": len(papers), "refereed": sum(p["refereed"] for p in papers),
            "citations": sum(p["citations"] or 0 for p in papers), "papers": papers}
    try:
        old = json.load(open(OUT))
        if {k: v for k, v in old.items() if k != "updated"} == data:
            print(f"no change ({len(papers)} papers)")
            return
    except (OSError, ValueError):
        pass
    data["updated"] = datetime.now(timezone.utc).date().isoformat()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(OUT + ".tmp", OUT)
    print(f"wrote {len(papers)} papers since {since()} to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
