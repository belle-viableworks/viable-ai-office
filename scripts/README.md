# Scripts (no Claude tokens)

Small Python jobs that run on GitHub Actions and write straight to Notion. Owned by the dashboard thread.

Planned:
- On each Vercel deploy: add a Shipped row to the Website Changelog (collection://42939dee-8f06-8137-bc44-000b08f94a6b, Version field) and an Activity Log row.
- Nightly: pull Metricool, Apollo and Search Console numbers into Notion.

Workflows go in `.github/workflows/`. Secrets (Notion token, API keys) go in the repo's Actions secrets, never in files.
