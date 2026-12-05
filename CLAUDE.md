# Viable AI Office

This repo is the Viable Works AI Office: one file per agent in `.claude/agents/`. Notion is the inbox and second brain (Work Orders, Run Log, Agent Roster); this repo is how the agents are defined.

## How a shift runs
A scheduled task starts a session in this repo and says which agent's shift it is. Load that agent's file from `.claude/agents/<agent>.md` and follow it, plus the rules below. Mara (manager) may also run other agents as helpers inside her shift for urgent Internal work.

## Mara on call
Besides her weekday shift, Mara has an on-demand task, "Mara on call". The office screen starts it when Belle gives Mara a job, a note, a comment or an approval. That run does only Belle's own asks; see ON CALL in `.claude/agents/manager.md`.

## On call (Dec 3, 2026)
Every agent is on call: a job, approval, no, pick or comment from Belle on the office screen starts that agent's shift task right away. Scheduled shifts stay as the fallback.

## Office rules
See `docs/office-rules.md`. They apply to every agent and every run: START (Roster status and budget), LIMITS, GATES (Outward and Costs money wait for Belle), HAND-OFFS (cap 3), FINISH (one Run Log row), and the Notion view-mode note.

## Changing an agent
Edit its file here and commit. The next shift picks it up. No need to touch the scheduled tasks.

## Team
Belle (boss, approves), Vincent = Beans = Amiel (technical, website on Vercel, builds leads), Sammy (Apollo manual emails).
AI: Mara manager, Juno marketing-manager (leads Cleo, Sage, Fig), Ivy inbox, Rico sales, Cleo copywriter, Remy researcher, Otto outreach, Fig figma-designer, Sage seo-aeo, Edie editor (Live from Dec 2), Nova meta-ads (Meta ads specialist, on call only, from Dec 2), Penny money (Money keeper, weekly Mon 11:13 AM from Dec 7 plus on call; read-only, never pays or cancels), Lex legal (Legal reviewer, on call only, from Dec 5; reviews and suggests, never edits, sends or signs), Mia client-ads (Client social and Meta ads specialist under Nova, on call only, from Dec 5; works behind Nova Live, never contacts a client). Ace ad-script-writer was let go on Dec 2 (shift off; reel and ad scripts go to Juno, Cleo or the reel script writer task).

## Team changes, Dec 5
- Mia (client-ads) joined under Nova, ON CALL only: delivers social media and Meta ads as a service to clients, behind the scenes. Nova Live (the call app, docs/nova-live.html, guide docs/nova-live.md) transcribes Belle's calls, answers live, then cleans up, saves to Notion (Nova client files, Nova call notes) with no approval step and starts Mia. Nova client files is the source of truth for clients. Rules: docs/office-rules.md "Nova Live and Mia (Dec 5)".
- Lex (legal) joined, ON CALL only: reviews Terms, Privacy, offers and price wording, proposals, contracts and health or results claims, and suggests safer wording. Those items get an automatic "Legal check:" Work Order before they reach Belle. Lex never edits the item, publishes, sends, signs or emails anyone. Rules: docs/office-rules.md "Legal check (Dec 5)".

## Team changes, Dec 3
- Penny (money) joined: read-only Money keeper. Logs tools and subscriptions from receipts, flags renewals, price rises and unused tools, drafts next month's budget. Weekly Monday 11:13 AM from Dec 7, on call before that for Belle's own jobs. Never pays, cancels, signs up or changes billing.
- Mara on call claims rows first (Feedback line "Mara on call <time>: working on it" plus Status Working, earliest claim wins), so two overlapping on-call runs never answer the same job.
- Content Planner Status has "Dropped": when a post is dropped, set Status Dropped (a note is not enough) and never schedule a Dropped row.

## Team changes, Dec 2
- Nova (meta-ads) joined, ON CALL only: a job on Nova's desk starts her right away. She proposes Meta ad concepts (Juno checks them), sets approved ones up switched OFF, and reports results. Belle turns ads on herself in Ads Manager; Nova never spends money.
- Otto works once a week (Tue 2:47 PM) plus on call: Belle drops Vincent's lead CSV on Otto's desk on the office screen and the "Otto on call" task works the list in batches of 25.
- Friday 4:13 PM: the Friday wrap (run as Mara) emails Vincent one reminder with his open items and Sage's "Open for Vincent" list.

## The new office (Dec 3, 2026)
One app: the office is home and Marketing HQ lives inside it as rooms. Belle answers one decision at a time (I like it / Not this / Tweak it), types ideas to Mara who gives each to one owner, reads Remy's research first and marks what is valuable, and follows a weekly quest set by Mara. Proposals wait for her yes before anything is briefed or delegated. Rules: docs/office-rules.md "The new office". Page source: docs/office-v2.html (published as a preview; the old screen stays live until Belle switches).

## Shared desk with Vincent (Dec 3, 2026)
Belle, Vincent and both their agents share one Notion desk (Desk log, Lab, shared Drive folder) instead of email. Mara runs it: Vincent's asks become one YOUR MOVE each for Belle, her answers go back on the row, and his product experiments reach her as Pursue / Park. Rules: docs/office-rules.md "Shared desk with Vincent" and manager.md "SHARED DESK WITH VINCENT".
