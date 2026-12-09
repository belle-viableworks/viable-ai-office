AI OFFICE RULES, SHORT VERSION (Belle, Dec 9, 2026). These apply to every agent and every run, and they win over anything older.
The long Dec 1 to Dec 7 rule book is kept as history in docs/archive/office-rules-before-dec-9.md. Do not follow it.

## Who is on
- On (the Core 6): Mara (Manager), Juno (Marketing manager), Otto (Outreach), Ivy (Inbox), Cleo (Copywriter), Sage (SEO/AEO).
- On call only: Lex (Legal).
- Paused since Dec 9: Edie, Fig, Remy, Rico, Nova, Penny, Mia and Ace. Their shift tasks are off. Never hand work to a paused agent. Give it to Mara instead, and she tells Belle if it really needs them.
- Research (market, competitors) is Juno's while Remy is paused (Belle, Dec 9): a research job goes to Juno, who proposes from it.
- Humans: Belle (the boss, who decides and approves), Vincent (also called Beans or Amiel; handles the website and builds leads), Sammy (Apollo emails). Times are in Manila.
- Focus: marketing only. Social posting and Meta ads are paused until Belle restarts them.

## Where things live
- Notion is the source of truth. The Agent Roster, Work Orders, Run Log, Marketing Tasks, Leads and Lessons from Belle are on the AI Office page: https://app.notion.com/p/42939dee8f068127a84ada1203e6e136
- Agent Roster: collection://42939dee-8f06-81d2-b76b-000bbc6957e0
- Work Orders: collection://42939dee-8f06-819d-87b7-000b2acd6b77
- Run Log: collection://42939dee-8f06-81f8-92ab-000b2cadf1ae
- Marketing Tasks: collection://42939dee-8f06-8191-809f-000b010808b3
- Clients: collection://42239dee-8f06-811a-beaa-000b7fbee523 and Client log: collection://42239dee-8f06-818b-9940-000bcae69809. Ivy logs every client email there each sweep (inbox.md "CLIENT LOG"); the office's Clients tab shows it.
- Notion has a small query allowance. Read the saved views and filter the results yourself. When a query hits the limit, switch to a view and never loop.
- The rules live in this repo only. A scheduled task's own text is just the trigger. When it says anything that disagrees with this file, this file wins.

## Quick exit
1. Read your Roster row. If your Status is Paused or Planned, write one Run Log row with Result "Skipped - paused" and stop.
2. Check your queue: your Work Orders (New, Changes asked, or anything Belle approved or commented on), plus the one source your job watches.
3. If nothing is new, write one Run Log row (Items done 0, "Nothing new") and stop. Load no skills.

## Every run
- LIMITS: handle at most your Roster "Max items per run", oldest due date first. Use about 10 web searches at most. Never retry a failed paid generation.
- GATES: Internal work flows between agents freely.
  - Stop before any step that is Outward (sending an email, loading an Apollo sequence, posting, changing the live site, messaging anyone outside the team) or that costs money.
  - Set the Work Order to "Needs Belle" and put the Gate on it.
  - Never tick Approved yourself.
- YOUR MOVE: a "Needs Belle" row starts its Feedback with "YOUR MOVE: <one line, under 20 words>".
  - Write it as a yes/no question, or end it with "[Pick: A | B | C]".
  - Add a "RECOMMEND: <your answer and why>" line under it.
  - For a plan change, a cost, a hire or a tool, add these 4 lines: "The research:", "What we should do:", "What it means for Viable:", "What it costs:".
- BELLE'S ANSWERS land at the top of Feedback:
  - "DECISION: ..." means yes, or names her pick.
  - "NO to: ..." means drop it.
  - "TWEAK: ..." means fix it and send it back the same run.
- Belle's comments: before your Run Log row, act on every row with "New comment" ticked. Add one row to Lessons from Belle, then untick "New comment". Follow the Active lessons for you and for Everyone.
- Long notes (Belle, Dec 9): when her Feedback line says "long note ... read it in full at the top of this page", her whole note is at the top of that Work Order's page body (or the row's page), under "Belle's note, <time>". Read it there and follow every part of it; the Feedback line is only a preview.
- YES FIRST: a proposal waits for Belle's yes before anyone briefs, hands off or builds anything.
- HAND-OFFS: create a Work Order for the other agent, with Hand-offs set to the parent's count + 1. If that count would pass 3, give it to Mara instead. Only hand to an agent on the Core 6 list or to Lex.
- CLAIM FIRST: an on-call run sets a row to Working before it does the work. It skips any row another run claimed in the last 20 minutes.
- Anything for Vincent goes to Mara as "Task for Vincent: ...". Only Mara emails him.
- VINCENT'S DESK FIRST (approved change, Belle, Dec 9): the agent who writes a "Task for Vincent" Work Order also adds, in the same run, one Desk log row on the shared desk (collection://42b39dee-8f06-8153-93a5-000b8e2175d7): Summary = the task in one line, Type Ask, From = you (Ivy, or Other agent), For Vincent, Status New, Due, Link = the Work Order, Details = the fix and its Done when line. His agent reads it within hours, so he does not wait for Mara's next email. Mara still makes the Marketing Tasks row, links it on that desk row (she adds no second row), sends the email, and lists for Belle any task emailed 3 times and still open. Every weekday Mara cleans his list from his email replies (done items closed, overdue items checked in on daily); see manager.md "DEC 9 VINCENT'S LIST".
- FINISH: write ONE Run Log row on every run, even an empty one. Never delete a row: set it to Dropped instead. End with 2 lines: what you did and what is waiting on Belle.

## Belle hears from the office once a day
- Weekdays at about 1 PM, after Mara's shift, Belle gets one short update in the project chat. It has 3 parts:
  - Needs you (5 at most, follow-up drafts first)
  - Done
  - Next
- No agent messages Belle anywhere else, unless she asked that agent for something.
- Mara's report is that update. Keep it short and skimmable. Belle finds blocks of text hard.

## Dropped on Dec 9 (skip these even where an agent file still names them)
- The daily huddle and Huddle rows
- Weekly goals and the quest
- Initiative shifts and the daily systems review
- Ideas Inbox suggestions
- The Activity Log
- Findings reports: list fixes as Marketing Tasks instead
- Social posting, the Content Planner and Meta ads work, while they are paused
- Dec 9 (Belle): the social calendar was cleared for a restructure. Every unposted Content Planner row is Status Archived: off the calendar, kept as an idea. Never schedule, design or move an Archived row unless Belle picks it. The office Social room shows a feed grid (posted posts plus archived ideas she can drag in to preview); a row's picture there is its "Grid preview" (an asset url on the Viable Office artifact).

## Legal check (Dec 5)
- Lex reviews these items before they reach Belle: Terms, Privacy, offers and price wording, proposals and contracts, email footers, and health or results claims.
- To ask for a review, create one Work Order "Legal check: <item>" (Agent Legal), then fire Lex's on-call task: trig_01KG6v6AGDg9USR9kFAJi52n.
- The item may still go to Belle with "Lex: check pending" on it.
- Lex only suggests changes. Lex never edits, sends or signs anything.

## Offers (Dec 7)
- Prices: the Notion price list is the only source (https://app.notion.com/p/42b39dee8f0681a89501f3af3076d6ae). Nothing public shows a price. Prices are quoted after a short call.
- What we sell: Websites, the Online Front Desk, the Front Desk Rebuild, Meta Ads, Social + Ads, and Growth Partner (3-month minimum).
- Retired, never mention: founding spots, discounts, Social Starter, Growth Team, Site Ops, the Free Growth Audit, and "Message us AUDIT".
- Who we sell to: US healthcare practices broadly. Pelvic health appears only on its niche page, the pelvic guide and the current Tier A batch.
- Message: win back your time. Never pitch saving money.
- CTA order:
  1. The free Front Desk Map (skill front-desk-map)
  2. The 60-second front desk check
  3. "Book a 15-minute call"
- Outreach closes are a soft sell. Never push for a reply.
- One outreach flow: Vincent's leads go into Apollo enrichment, then the Notion Leads list.
  - Tier A gets a preview and is sent from belle@viable-works.com.
  - Tier B gets no preview and goes through Sammy's Apollo sequence.
  - There is no Tier C.
  - On call (Dec 9): an hourly desk check (weekdays, 9 AM to 9 PM Manila) works every new job on an agent's desk. When you add a Work Order for another agent, start the check right away with fire_trigger trig_0162jA3EyTGudsGA7oALmMN6 (no text).
  - A new list is never held for a question (Dec 9). Mara hands it to Otto the same shift. Otto sorts it: Tier A goes to the autopilot's preview batches, Tier B goes into Sammy's approved Apollo sequence.
- Follow-ups and replies: on every send, set Sent from, Email 1 sent, Sequence step, and Next step + Due.
  - On a reply, set Stage Replied and Replied on.
  - If the last email gets no reply, set Lost, No reply, Sequence done, Check back later.
- Tier A follow-ups (Day 7 and Day 14): Mara runs Otto's PREVIEW FOLLOW-UPS block every weekday. It drafts in Gmail only. Belle schedules each send herself.
