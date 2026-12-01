#!/usr/bin/env python3
"""Wake an agent only when the board has work for it. No Claude usage unless it fires.

Reads the Roster, Work Orders and Run Log, works out which on-demand agents have something to do,
and starts that agent's scheduled task through its Fire URL. Agents with "wake": "schedule" in
office.json are left to their own schedule.

Secrets (GitHub Actions): NOTION_TOKEN, and one FIRE_TOKEN_<NAME> per on-demand agent
(NAME = agent name in capitals with _ for spaces and slashes, e.g. FIRE_TOKEN_AD_SCRIPT_WRITER).
Get each token in claude.ai: open the scheduled task, Edit, Trigger +, API, Generate token.

  python office_gate.py --dry-run     # print who would be woken, start nothing
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import re
import urllib.request

from notion_lib import Notion

HERE = pathlib.Path(__file__).parent
FIRE = "https://api.anthropic.com/v1/claude_code/routines/%s/fire"
COOLDOWN_HOURS = 3  # don't wake the same agent again this soon; stops loops when a job stays open


def secret_name(agent):
    return "FIRE_TOKEN_" + re.sub(r"[^A-Z0-9]+", "_", agent.upper()).strip("_")


def work_for(agent, orders):
    """The open jobs that this agent should act on now."""
    mine = [w for w in orders if w.get("Agent") == agent]
    todo = [w for w in mine if w.get("Status") in ("New", "Changes asked")]
    if agent == "Inbox":  # also: replies Belle ticked Approved and Ivy has not sent yet
        todo += [w for w in mine if w.get("Status") == "Needs Belle" and w.get("Approved")]
    if agent == "Editor":  # drafts waiting for Belle that Edie has not checked yet
        todo += [w for w in orders if w.get("Status") == "Needs Belle" and w.get("Agent") != "Inbox"
                 and not (w.get("Feedback") or "").startswith("Edie:") and w.get("Output")]
    return todo


def last_run(agent, runs):
    stamps = [r.get("Date") or r.get("_created") for r in runs if r.get("Agent") == agent]
    stamps = [parse(s) for s in stamps if s]
    return max(stamps) if stamps else None


def parse(s):
    d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def decide(cfg, roster, orders, runs, now):
    """Return a list of (agent config, reason) to wake, and a list of (agent name, why not)."""
    status = {r.get("Agent"): r.get("Status") for r in roster}
    wake, skip = [], []
    for a in cfg["agents"]:
        if a.get("wake") != "on_demand":
            continue
        if status.get(a["roster"]) != "Live":
            skip.append((a["name"], "Roster status is %s" % status.get(a["roster"])))
            continue
        todo = work_for(a["name"], orders)
        if not todo:
            skip.append((a["name"], "no work on the board"))
            continue
        lr = last_run(a["name"], runs)
        if lr and (now - lr) < dt.timedelta(hours=COOLDOWN_HOURS):
            skip.append((a["name"], "ran %.1f h ago" % ((now - lr).total_seconds() / 3600)))
            continue
        wake.append((a, "%d job%s waiting" % (len(todo), "" if len(todo) == 1 else "s")))
    return wake, skip


def fire(agent, reason):
    token = os.environ.get(secret_name(agent["name"]))
    if not token:
        return "no %s secret, not started" % secret_name(agent["name"])
    req = urllib.request.Request(
        FIRE % agent["trigger"], method="POST",
        data=json.dumps({"text": "office_gate: " + reason}).encode(),
        headers={"Authorization": "Bearer " + token, "anthropic-beta": "experimental-cc-routine-2026-04-01",
                 "anthropic-version": "2023-06-01", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("claude_code_session_url", "started")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = json.loads((HERE / "office.json").read_text())
    db, n = cfg["databases"], Notion()
    roster = n.query(db["roster"])
    orders = n.query(db["work_orders"], {"property": "Status", "status": {"does_not_equal": "Dropped"}})
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).isoformat()
    runs = n.query(db["run_log"], {"timestamp": "created_time", "created_time": {"on_or_after": since}})
    wake, skip = decide(cfg, roster, orders, runs, dt.datetime.now(dt.timezone.utc))
    for name, why in skip:
        print("skip  %-18s %s" % (name, why))
    for a, why in wake:
        print("WAKE  %-18s %s -> %s" % (a["name"], why, "(dry run)" if args.dry_run else fire(a, why)))
    if not wake:
        print("Nobody to wake.")


if __name__ == "__main__":
    main()
