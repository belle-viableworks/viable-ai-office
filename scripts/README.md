# Scripts (no Claude tokens)

Small Python jobs that run on GitHub Actions and write straight to Notion. Owned by the dashboard thread.

Planned:
- On each Vercel deploy: add a Shipped row to the Website Changelog (collection://42939dee-8f06-8137-bc44-000b08f94a6b, Version field) and an Activity Log row.
- Nightly: pull Metricool, Apollo and Search Console numbers into Notion.

Workflows go in `.github/workflows/`. Secrets (Notion token, API keys) go in the repo's Actions secrets, never in files.

## Office scripts (ready, waiting for the repo and secrets)

Run by `.github/workflows/office.yml`. Both read `office.json` (agents, shift times, Notion database ids) and need no Claude tokens.

| Script | When | What it does |
|---|---|---|
| `office_gate.py` | Hourly, Mon to Sat, 8 AM to 7 PM Manila (schedule line is off in the workflow until the first agent is on-demand) | The front desk. Looks at Work Orders. Wakes an agent only when it has a job waiting (New or Changes asked, plus approved replies for Inbox and drafts for Editor). Never wakes the same agent twice within 3 hours. Only touches agents marked `"wake": "on_demand"` in `office.json`. |
| `office_health.py` | Daily, 8:43 PM Manila | The watchdog. Flips Roster rows from Planned to Live on their start date, writes a "Missed shift" row to the Activity Log when a shift left no Run Log row, and flags any agent over its monthly credit budget (`--enforce` also pauses it). |

Secrets to add in the repo's Actions settings:
- `NOTION_TOKEN`: a Notion integration token with access to the AI Office databases.
- `FIRE_TOKEN_<AGENT>` for each on-demand agent (for example `FIRE_TOKEN_SALES`, `FIRE_TOKEN_AD_SCRIPT_WRITER`). Made in claude.ai: open the scheduled task, Edit, add an API trigger, Generate token. It is shown once.

To move an agent from fixed shifts to wake-on-work: set its `wake` to `on_demand` in `office.json`, add its fire token, then turn off its fixed schedule.

Try without changing anything: `python3 office_gate.py --dry-run` and `python3 office_health.py --dry-run`.
Tests (offline, no network): `python3 tests/test_office.py`.

## Website numbers (Belle, Dec 14: the office's Website tab)

`website_numbers.py`, run nightly at 5:23 AM Manila by `.github/workflows/website-numbers.yml`. Pulls Search Console (impressions, clicks, CTR, position, top searches and pages) and GA4 (visitors, sessions, engaged sessions, visits sent by AI tools, lead events) into the Notion "Website numbers" table, one row per Mon to Sun week. A week is marked Complete 4 days after its Sunday (Google's data settles). No Claude tokens, $0.

Secrets (repo Actions settings; only the repo owner can add them):
- `GOOGLE_SA_JSON`: the whole JSON key of the read-only service account "office-numbers" (Viewer in GA4, Restricted in Search Console). Never put it in Notion, the Desk log or an email to a group.
- `GA4_PROPERTY_ID`: the numeric GA4 property id.
- `GSC_SITE`: the Search Console property, e.g. `sc-domain:viable-works.com` or `https://www.viable-works.com/`.
- `NOTION_WEBSITE_TOKEN`: a Notion internal integration ("Viable office numbers") connected ONLY to the Website numbers table. Kept apart from `NOTION_TOKEN` on purpose: adding `NOTION_TOKEN` would also switch on the old housekeeping jobs in `office.yml`.

First run: Actions, "Website numbers", Run workflow, weeks = 8 (fills the sparklines). Without the secrets the job skips quietly.
Try without writing: `python3 website_numbers.py --dry-run --weeks 2`. Tests: `python3 tests/test_website_numbers.py`.
