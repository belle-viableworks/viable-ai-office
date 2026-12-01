"""Offline checks for the office scripts: fake Notion pages in the real API shape, no network."""
import datetime as dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import notion_lib as N
import office_gate as G
import office_health as H

CFG = json.loads((pathlib.Path(__file__).parent.parent / "office.json").read_text())
UTC = dt.timezone.utc


def page(created="2026-12-01T06:00:00.000Z", **props):
    out = {}
    for k, (t, v) in props.items():
        if t in ("title", "rich_text"):
            out[k] = {"type": t, t: [{"plain_text": v}]}
        elif t in ("select", "status"):
            out[k] = {"type": t, t: {"name": v} if v else None}
        elif t == "date":
            out[k] = {"type": t, t: {"start": v} if v else None}
        else:
            out[k] = {"type": t, t: v}
    return N.flat({"id": "id-" + str(abs(hash(json.dumps(props))) % 9999), "url": "https://app.notion.com/p/x", "created_time": created, "properties": out})


def roster(**status):
    rows = []
    for a in CFG["agents"]:
        st = status.get(a["nick"], "Live")
        rows.append(page(Agent=("title", a["roster"]), Status=("select", st), Start=("date", "2026-12-08" if st == "Planned" else None),
                         **{"Credit budget PHP per month": ("number", 500 if a["nick"] == "Fig" else 0)}))
    return rows


def wo(agent, status, approved=False, feedback="", output="https://app.notion.com/p/out"):
    return page(Request=("title", "job"), Agent=("select", agent), Status=("status", status), Approved=("checkbox", approved),
                Feedback=("rich_text", feedback), Output=("url", output))


def run(agent, when, credits=0):
    return page(created=when, Run=("title", agent), Agent=("select", agent), Date=("date", when), **{"Credits spent PHP": ("number", credits)})


def test_flat_reads_real_shapes():
    w = wo("Copywriter", "Needs Belle", approved=True, feedback="Edie: checked")
    assert w["Agent"] == "Copywriter" and w["Status"] == "Needs Belle" and w["Approved"] is True and w["Feedback"].startswith("Edie:")


def test_gate_wakes_only_on_demand_agents_with_work():
    cfg = json.loads(json.dumps(CFG))
    for a in cfg["agents"]:
        if a["name"] in ("Sales", "Copywriter", "Editor", "Ad script writer"):
            a["wake"] = "on_demand"
    now = dt.datetime(2026, 12, 9, 2, 0, tzinfo=UTC)
    orders = [wo("Copywriter", "New"), wo("Manager", "New"), wo("Copywriter", "Needs Belle"), wo("Inbox", "Needs Belle")]
    wake, skip = G.decide(cfg, roster(Ace="Planned"), orders, [], now)
    names = [a["name"] for a, _ in wake]
    assert names == ["Copywriter", "Editor"], names           # Sales has nothing; Manager is on its own schedule
    assert ("Ad script writer", "Roster status is Planned") in skip
    assert ("Sales", "no work on the board") in skip
    # Edie already checked the draft, and Cleo ran an hour ago: nobody wakes
    orders = [wo("Copywriter", "New"), wo("Copywriter", "Needs Belle", feedback="Edie: checked - fixed a typo")]
    wake, skip = G.decide(cfg, roster(), orders, [run("Copywriter", "2026-12-09T01:00:00.000Z")], now)
    assert wake == [] and any(n == "Copywriter" and "ran" in why for n, why in skip), (wake, skip)


def test_inbox_wakes_for_approved_replies():
    assert len(G.work_for("Inbox", [wo("Inbox", "Needs Belle", approved=True), wo("Inbox", "Needs Belle")])) == 1


def test_secret_names():
    assert G.secret_name("Ad script writer") == "FIRE_TOKEN_AD_SCRIPT_WRITER" and G.secret_name("SEO/AEO") == "FIRE_TOKEN_SEO_AEO"


def test_health_start_dates_missed_shifts_and_budget():
    now = dt.datetime(2026, 12, 8, 12, 43, tzinfo=UTC)  # Tue Dec 8, 8:43 PM Manila
    local_now = dt.datetime(2026, 12, 8, 20, 43)
    def stamp(start):  # shift start (Manila) plus 3 minutes, as a UTC stamp
        return (start + dt.timedelta(minutes=3) - dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:00.000Z")
    # every shift that was due got a Run Log row, except Otto's
    runs = [run(a["name"], stamp(st)) for a in CFG["agents"] if a["name"] != "Outreach"
            for st in H.due_shifts(a, local_now)]
    runs.append(run("Figma designer", "2026-12-04T02:00:00.000Z", credits=600))
    acts = H.plan(CFG, roster(Ace="Planned", Edie="Planned"), runs, runs, set(), now)
    kinds = sorted((k, a["nick"]) for k, a, _, _ in acts)
    assert kinds == [("budget", "Fig"), ("go_live", "Ace"), ("go_live", "Edie"), ("missed", "Otto")], kinds
    msg = [m for k, _, _, m in acts if k == "missed"][0]
    assert msg == "Missed shift: Otto (Outreach) Tue Dec 8, 2:47 PM", msg
    # already logged today: not logged twice
    again = H.plan(CFG, roster(), runs, runs, {msg}, now)
    assert [k for k, *_ in again] == ["budget"], again


def test_health_date_only_rows_fall_back_to_created_time():
    now = dt.datetime(2026, 12, 2, 12, 43, tzinfo=UTC)  # Wed
    r = run("Copywriter", "2026-12-02T07:56:00.000Z")  # 3:56 PM Manila, just after her 3:53 PM shift
    r["Date"] = "2026-12-02"  # older rows have a date with no time
    acts = H.plan(CFG, roster(), [r], [r], set(), now)
    assert not any(k == "missed" and a["nick"] == "Cleo" for k, a, _, _ in acts)
    assert any(k == "missed" and a["nick"] == "Mara" for k, a, _, _ in acts)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
