#!/usr/bin/env python3
"""Daily housekeeping for the AI office. No Claude usage.

1. Start dates: a Roster row that is Planned with Start on or before today becomes Live.
2. Missed shifts: every shift in office.json that should have run in the last day and has no
   Run Log row gets one "Blocked" row in the Activity Log (the dashboard shows it).
3. Budgets: adds up this month's "Credits spent PHP" per agent and flags anyone at or over the
   Roster "Credit budget PHP per month". With --enforce it also sets that agent to Paused.

Secret: NOTION_TOKEN.   python office_health.py --dry-run   prints what it would change.
"""
import argparse
import datetime as dt
import json
import pathlib

import notion_lib as N

HERE = pathlib.Path(__file__).parent
GRACE_MIN = 90  # a shift is "missed" when no Run Log row shows up this long after it should start


def parse(s):
    d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def due_shifts(agent, now_local, hours=26):
    """Shift start times (local, naive) in the last `hours` that are past their grace period."""
    out = []
    for back in range(0, 3):
        day = (now_local - dt.timedelta(days=back)).date()
        dow = (day.weekday() + 1) % 7  # 0 = Sunday
        for s in agent.get("shifts", []):
            if dow not in s["days"]:
                continue
            h, m = map(int, s["at"].split(":"))
            start = dt.datetime.combine(day, dt.time(h, m))
            if now_local - dt.timedelta(hours=hours) <= start <= now_local - dt.timedelta(minutes=GRACE_MIN):
                out.append(start)
    return sorted(out)


def missed(agent, runs, now_local, tz):
    """Shifts with no Run Log row between their start and the next shift (or now)."""
    stamps = []
    for r in runs:
        if r.get("Agent") != agent["name"]:
            continue
        raw = r.get("Date") or r.get("_created")
        if not raw:
            continue
        if len(raw) <= 10:  # date only: fall back to when the row was made
            raw = r.get("_created") or raw
        stamps.append(parse(raw).astimezone(tz).replace(tzinfo=None))
    shifts = due_shifts(agent, now_local)
    out = []
    for i, start in enumerate(shifts):
        end = shifts[i + 1] if i + 1 < len(shifts) else now_local
        if not any(start - dt.timedelta(minutes=10) <= t <= end for t in stamps):
            out.append(start)
    return out


def plan(cfg, roster, runs, month_runs, activity_titles, now_utc):
    tz = dt.timezone(dt.timedelta(hours=cfg["timezone_offset_hours"]))
    now_local = now_utc.astimezone(tz).replace(tzinfo=None)
    today = now_local.date().isoformat()
    by_name = {r.get("Agent"): r for r in roster}
    actions = []
    for a in cfg["agents"]:
        row = by_name.get(a["roster"])
        if not row:
            continue
        if row.get("Status") == "Planned" and row.get("Start") and row["Start"][:10] <= today:
            actions.append(("go_live", a, row, "%s starts today: Roster set to Live" % a["nick"]))
            continue
        if row.get("Status") != "Live":
            continue
        if a.get("wake") == "schedule":
            for start in missed(a, runs, now_local, tz):
                msg = "Missed shift: %s (%s) %s" % (a["nick"], a["name"], start.strftime("%a %b %-d, %-I:%M %p"))
                if msg not in activity_titles:
                    actions.append(("missed", a, row, msg))
        spent = sum((r.get("Credits spent PHP") or 0) for r in month_runs if r.get("Agent") == a["name"])
        budget = row.get("Credit budget PHP per month")
        if budget and spent >= budget:
            msg = "Budget reached: %s spent PHP %.0f of %.0f in %s" % (a["nick"], spent, budget, now_local.strftime("%B"))
            if msg not in activity_titles:
                actions.append(("budget", a, row, msg))
    return actions


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--enforce", action="store_true", help="pause agents that reached their budget")
    args = ap.parse_args()
    cfg = json.loads((HERE / "office.json").read_text())
    db, n = cfg["databases"], N.Notion()
    now = dt.datetime.now(dt.timezone.utc)
    month_start = now.astimezone(dt.timezone(dt.timedelta(hours=cfg["timezone_offset_hours"]))).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    roster = n.query(db["roster"])
    month_runs = n.query(db["run_log"], {"timestamp": "created_time", "created_time": {"on_or_after": month_start.isoformat()}})
    recent = [r for r in month_runs if r.get("_created") and parse(r["_created"]) >= now - dt.timedelta(days=3)]
    acts = n.query(db["activity_log"], {"timestamp": "created_time", "created_time": {"on_or_after": (now - dt.timedelta(days=3)).isoformat()}})
    titles = {a.get("What happened") for a in acts}
    actions = plan(cfg, roster, recent, month_runs, titles, now)
    for kind, a, row, msg in actions:
        print(("(dry run) " if args.dry_run else "") + msg)
        if args.dry_run:
            continue
        if kind == "go_live":
            n.update(row["_id"], {"Status": N.select("Live")})
        if kind == "budget" and args.enforce:
            n.update(row["_id"], {"Status": N.select("Paused")})
        n.create(db["activity_log"], {
            "What happened": N.title(msg), "When": N.date(now.isoformat()), "Who": N.select("Script"),
            "Kind": N.select("Started" if kind == "go_live" else "Blocked"), "Channel": N.select("Ops & dashboard"),
            "Source": N.text("office_health.py")})
    if not actions:
        print("Office is healthy: no missed shifts, no start dates due, budgets fine.")


if __name__ == "__main__":
    main()
