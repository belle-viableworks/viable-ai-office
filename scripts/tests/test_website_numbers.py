"""Offline checks for website_numbers.py: fake GA4 and Search Console answers, no network."""
import datetime as dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import website_numbers as W


def test_weeks_are_mondays_newest_first():
    w = W.week_starts(dt.date(2026, 12, 16), 3)  # a Wednesday
    assert w == [dt.date(2026, 12, 14), dt.date(2026, 12, 7), dt.date(2026, 11, 30)], w
    assert W.week_label(dt.date(2026, 12, 7)) == "Dec 7 to 13"
    assert W.week_label(dt.date(2026, 11, 30)) == "Nov 30 to Dec 6"


def test_ai_sources_are_named():
    assert W.ai_name("chatgpt.com") == "ChatGPT"
    assert W.ai_name("perplexity.ai") == "Perplexity"
    assert W.ai_name("gemini.google.com") == "Gemini"
    assert W.ai_name("copilot.microsoft.com") == "Copilot"
    assert W.ai_name("claude.ai") == "Claude"
    assert W.ai_name("google") is None and W.ai_name("(direct)") is None


def test_ga4_and_gsc_fold_into_one_row():
    ga = W.parse_ga4(40, 55, 30, 3,
                     channels=[(["Organic Search"], [20]), (["Direct"], [25])],
                     sources=[(["chatgpt.com"], [4]), (["chat.openai.com"], [1]), (["perplexity.ai"], [2])],
                     pages=[(["/"], [60, 30]), (["/secret-patient-test"], [12, 9])],
                     events=[(["generate_lead"], [2]), (["book_call"], [1]), (["page_view"], [0])])
    assert ga["AI visits"] == 7 and ga["AI sources"][0] == {"c": "ChatGPT", "s": 5}, ga
    assert [e["e"] for e in ga["Lead events"]] == ["generate_lead", "book_call"]
    sc = W.parse_gsc([{"clicks": 3, "impressions": 410, "ctr": 0.0073, "position": 18.24}],
                     [{"keys": ["viable works"], "clicks": 3, "impressions": 90, "position": 2.1},
                      {"keys": ["pelvic floor pt website design"], "clicks": 0, "impressions": 120, "position": 31.4}],
                     [{"keys": ["https://www.viable-works.com/"], "clicks": 3, "impressions": 200, "position": 9},
                      {"keys": ["https://www.viable-works.com/pelvic-floor-physical-therapy-marketing"], "clicks": 0, "impressions": 150, "position": 30}])
    assert sc["Top searches"][0]["q"] == "pelvic floor pt website design"  # sorted by impressions
    assert sc["Gsc pages"][0]["p"] == "/"
    p = W.props_for(dt.date(2026, 12, 7), dt.date(2026, 12, 14), ga, sc, "2026-12-14T05:23+08:00")
    assert p["Week"]["title"][0]["text"]["content"] == "Dec 7 to 13"
    assert p["Complete"]["checkbox"] is False  # Sunday was only 1 day ago
    assert p["Google impressions"]["number"] == 410 and p["Visitors"]["number"] == 40 and p["AI visits"]["number"] == 7
    pages = json.loads(p["Top pages"]["rich_text"][0]["text"]["content"])
    assert pages[0] == {"p": "/", "i": 200, "c": 3, "pos": 9, "v": 60}, pages[0]
    assert pages[-1]["p"] == "/secret-patient-test" and pages[-1]["v"] == 12  # GA4-only page kept
    later = W.props_for(dt.date(2026, 12, 7), dt.date(2026, 12, 17), ga, sc, "x")
    assert later["Complete"]["checkbox"] is True


def test_compact_fits_notion():
    rows = [{"q": "x" * 150, "i": i} for i in range(30)]
    s = W.compact(rows, keep=30)
    assert len(s) <= 1900 and json.loads(s)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
