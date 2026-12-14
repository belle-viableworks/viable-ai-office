"""Nightly website numbers: GA4 + Google Search Console -> Notion "Website numbers" (one row per week).

No Claude usage. Runs on GitHub Actions (.github/workflows/website-numbers.yml), about 5:23 AM Manila.
The office Website tab reads the rows; Sage reads them for the Friday review and the weekly move.

Secrets (repo Actions secrets, never in files):
  GOOGLE_SA_JSON   the whole JSON key of a read-only Google service account
  GA4_PROPERTY_ID  the numeric GA4 property id (Admin > Property details), not the G- measurement id
  GSC_SITE         the Search Console property, e.g. "sc-domain:viable-works.com" or "https://www.viable-works.com/"
  NOTION_TOKEN     a Notion integration token that can edit the "Website numbers" database

Try it: python3 scripts/website_numbers.py --dry-run           (prints the rows, writes nothing)
        python3 scripts/website_numbers.py --weeks 8           (first run: fill the last 8 weeks)
Weeks run Monday to Sunday. A week's row is marked Complete once its Sunday is 4 days back,
because Search Console numbers arrive 2 to 3 days late.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import notion_lib as N

CFG = json.loads((pathlib.Path(__file__).parent / "office.json").read_text())
DB = CFG["databases"]["website_numbers"]
MANILA = dt.timezone(dt.timedelta(hours=8))

# Sources that mean "an AI answer sent this visitor". Matched against GA4 sessionSource.
AI_SOURCES = [
    ("ChatGPT", r"chatgpt|openai"),
    ("Perplexity", r"perplexity"),
    ("Gemini", r"gemini|bard"),
    ("Copilot", r"copilot|bing\.com/chat|edgeservices"),
    ("Claude", r"claude|anthropic"),
    ("Other AI", r"you\.com|phind|deepseek|meta\.ai|grok|mistral|poe\.com"),
]
AI_RE = "|".join(p for _, p in AI_SOURCES)


def week_starts(today, n):
    """Mondays of the last n weeks, newest first (this week included)."""
    monday = today - dt.timedelta(days=today.weekday())
    return [monday - dt.timedelta(weeks=i) for i in range(n)]


def week_label(start):
    end = start + dt.timedelta(days=6)
    a = start.strftime("%b ") + str(start.day)
    b = (end.strftime("%b ") if end.month != start.month else "") + str(end.day)
    return "%s to %s" % (a, b)


def ai_name(source):
    s = (source or "").lower()
    for name, pat in AI_SOURCES:
        if re.search(pat, s):
            return name
    return None


def compact(rows, keep=10, limit=1900):
    """JSON list trimmed so it fits one Notion text property."""
    rows = rows[:keep]
    while rows:
        s = json.dumps(rows, separators=(",", ":"), ensure_ascii=False)
        if len(s) <= limit:
            return s
        rows = rows[:-1]
    return "[]"


# ---------------- Google ----------------

class Google:
    def __init__(self, key_json):
        from google.oauth2 import service_account
        from google.auth.transport.requests import AuthorizedSession
        creds = service_account.Credentials.from_service_account_info(
            json.loads(key_json),
            scopes=["https://www.googleapis.com/auth/analytics.readonly",
                    "https://www.googleapis.com/auth/webmasters.readonly"])
        self.s = AuthorizedSession(creds)

    def post(self, url, body):
        r = self.s.post(url, json=body, timeout=60)
        if r.status_code >= 400:
            raise SystemExit("Google said %s for %s: %s" % (r.status_code, url.split("/v1")[0], r.text[:400]))
        return r.json()


def ga4(g, prop, start, end):
    url = "https://analyticsdata.googleapis.com/v1beta/properties/%s:runReport" % prop
    rng = [{"startDate": start.isoformat(), "endDate": end.isoformat()}]

    def run(dims, mets, limit=50, order=None, flt=None):
        body = {"dateRanges": rng, "metrics": [{"name": m} for m in mets], "limit": limit}
        if dims:
            body["dimensions"] = [{"name": d} for d in dims]
        if order:
            body["orderBys"] = [{"metric": {"metricName": order}, "desc": True}]
        if flt:
            body["dimensionFilter"] = flt
        res = g.post(url, body)
        out = []
        for r in res.get("rows", []):
            d = [x.get("value") for x in r.get("dimensionValues", [])]
            m = [float(x.get("value") or 0) for x in r.get("metricValues", [])]
            out.append((d, m))
        return out

    tot = run([], ["activeUsers", "sessions", "engagedSessions", "keyEvents"])
    users, sessions, engaged, keyev = (tot[0][1] if tot else [0, 0, 0, 0])
    channels = run(["sessionDefaultChannelGroup"], ["sessions"], 20, "sessions")
    sources = run(["sessionSource"], ["sessions"], 200, "sessions",
                  {"filter": {"fieldName": "sessionSource",
                              "stringFilter": {"matchType": "FULL_REGEXP", "value": ".*(%s).*" % AI_RE, "caseSensitive": False}}})
    pages = run(["pagePath"], ["screenPageViews", "activeUsers"], 10, "screenPageViews")
    events = run(["eventName"], ["keyEvents"], 20, "keyEvents")
    return parse_ga4(users, sessions, engaged, keyev, channels, sources, pages, events)


def parse_ga4(users, sessions, engaged, keyev, channels, sources, pages, events):
    ai = {}
    for d, m in sources:
        name = ai_name(d[0])
        if name:
            ai[name] = ai.get(name, 0) + int(m[0])
    return {
        "Visitors": int(users), "Sessions": int(sessions), "Engaged sessions": int(engaged), "Leads": int(keyev),
        "AI visits": sum(ai.values()),
        "Sources": [{"c": d[0], "s": int(m[0])} for d, m in channels],
        "AI sources": [{"c": k, "s": v} for k, v in sorted(ai.items(), key=lambda x: -x[1])],
        "Top pages": [{"p": d[0], "v": int(m[0]), "u": int(m[1])} for d, m in pages],
        "Lead events": [{"e": d[0], "n": int(m[0])} for d, m in events if m[0] > 0],
    }


def gsc(g, site, start, end):
    from urllib.parse import quote
    url = "https://www.googleapis.com/webmasters/v3/sites/%s/searchAnalytics/query" % quote(site, safe="")
    base = {"startDate": start.isoformat(), "endDate": end.isoformat(), "dataState": "all"}
    tot = g.post(url, dict(base)).get("rows", [])
    q = g.post(url, dict(base, dimensions=["query"], rowLimit=250)).get("rows", [])
    p = g.post(url, dict(base, dimensions=["page"], rowLimit=250)).get("rows", [])
    return parse_gsc(tot, q, p)


def parse_gsc(tot, q, p):
    t = tot[0] if tot else {}
    def top(rows, key):
        rows = sorted(rows, key=lambda r: (-r.get("impressions", 0), -r.get("clicks", 0)))
        return [{key: r["keys"][0], "i": int(r.get("impressions", 0)), "c": int(r.get("clicks", 0)),
                 "pos": round(r.get("position", 0), 1)} for r in rows]
    pages = top(p, "p")
    for r in pages:
        r["p"] = re.sub(r"^https?://(www\.)?viable-works\.com", "", r["p"]) or "/"
    return {
        "Google impressions": int(t.get("impressions", 0)), "Google clicks": int(t.get("clicks", 0)),
        "Google CTR": round(t.get("ctr", 0), 4), "Google position": round(t.get("position", 0), 1) if t else None,
        "Top searches": top(q, "q"), "Gsc pages": pages,
    }


# ---------------- Notion ----------------

def props_for(start, today, ga, sc, now_iso):
    end = start + dt.timedelta(days=6)
    p = {
        "Week": N.title(week_label(start)),
        "Week start": N.date(start.isoformat()),
        "Complete": {"checkbox": (today - end).days >= 4},
        "Updated": {"date": {"start": now_iso}},
        "Filled by": N.select("Nightly pull"),
    }
    for k in ("Visitors", "Sessions", "Engaged sessions", "Leads", "AI visits",
              "Google impressions", "Google clicks", "Google CTR", "Google position"):
        v = (ga or {}).get(k, (sc or {}).get(k))
        if v is not None:
            p[k] = {"number": v}
    if sc:
        # Top pages = Google pages with GA4 views folded in, so one list answers "which pages work"
        views = {r["p"]: r for r in (ga or {}).get("Top pages", [])}
        pages = []
        for r in sc["Gsc pages"][:10]:
            v = views.pop(r["p"], None)
            pages.append(dict(r, v=v["v"] if v else 0))
        for path, v in list(views.items())[: max(0, 10 - len(pages))]:
            pages.append({"p": path, "i": 0, "c": 0, "v": v["v"]})
        p["Top searches"] = N.text(compact(sc["Top searches"]))
        p["Top pages"] = N.text(compact(pages))
    elif ga:
        p["Top pages"] = N.text(compact([{"p": r["p"], "v": r["v"]} for r in ga["Top pages"]]))
    if ga:
        p["Sources"] = N.text(compact(ga["Sources"], 12))
        p["AI sources"] = N.text(compact(ga["AI sources"]))
        p["Lead events"] = N.text(compact(ga["Lead events"]))
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weeks", type=int, default=2, help="how many weeks to refresh, newest first (first run: 8)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    key, prop, site = os.environ.get("GOOGLE_SA_JSON", ""), os.environ.get("GA4_PROPERTY_ID", ""), os.environ.get("GSC_SITE", "")
    if not key or not (prop or site):
        print("GOOGLE_SA_JSON and GA4_PROPERTY_ID or GSC_SITE are not set yet. Skipping.")
        return
    g = Google(key)
    now = dt.datetime.now(MANILA)
    today = now.date()
    yesterday = today - dt.timedelta(days=1)
    notion = None if a.dry_run else N.Notion()
    existing = {}
    if notion:
        for r in notion.query(DB, limit=200):
            if r.get("Week start"):
                existing[r["Week start"][:10]] = r["_id"]

    for start in week_starts(today, a.weeks):
        end = min(start + dt.timedelta(days=6), yesterday)
        if end < start:
            continue  # Monday: this week has no full day yet
        ga = ga4(g, prop, start, end) if prop else None
        sc = gsc(g, site, start, end) if site else None
        props = props_for(start, today, ga, sc, now.isoformat(timespec="minutes"))
        line = "%s: %s visitors, %s AI visits, %s on Google, %s clicks, %s leads" % (
            week_label(start), (ga or {}).get("Visitors", "-"), (ga or {}).get("AI visits", "-"),
            (sc or {}).get("Google impressions", "-"), (sc or {}).get("Google clicks", "-"), (ga or {}).get("Leads", "-"))
        if a.dry_run:
            print(line)
            continue
        pid = existing.get(start.isoformat())
        if pid:
            notion.update(pid, props)
        else:
            notion.create(DB, props)
        print(line)


if __name__ == "__main__":
    main()
