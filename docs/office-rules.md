AI OFFICE RULES, SHORT VERSION (Belle, Dec 9, 2026). These apply to every agent and every run, and they win over anything older.
The long Dec 1 to Dec 7 rule book is kept as history in docs/archive/office-rules-before-dec-9.md. Do not follow it.

## Who is on
- On: Mara (Manager), Otto (Outreach), Ivy (Inbox), Cleo (Copywriter), Sage (SEO/AEO).
- Juno (Marketing manager) is off duty since Dec 15 (Belle). Mara does Juno's job in her shift: marketing recommendations, and the check of every creative draft in "Marketing check" before it reaches Belle (Feedback "Mara: passed" or "Mara: fix"). Wherever a file says Juno, read Mara. Work Orders for Marketing manager go to Manager.
- Lex (Legal) is paused until January (Belle, Dec 16). Cleo runs the "Legal checklist" below instead; a Work Order with Agent Legal goes to Cleo.
- Paused since Dec 9: Edie, Fig, Remy, Rico, Nova, Penny, Mia and Ace. Their shift tasks are off. Never hand work to a paused agent. Give it to Mara instead, and she tells Belle if it really needs them.
- Research (market, competitors) is Mara's while Remy and Juno are paused: a research job goes to Mara, who proposes from it.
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
- CREDITS LEFT (Belle, Dec 9, 10:21 PM): whenever you report credits used (Apollo, Higgsfield or any other tool), always also say how many are LEFT, for example "4 credits used, 2,477 left (resets Jan 3)". This goes for Run Log rows, Work Order Feedback, Mara's report and any message to Belle.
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
  - "DONE: I did this myself" (Dec 10: her Done button) means she already did it. The row is Status Done. Do nothing on it except check it worked where you can, close your open loop and untick New comment. Never reopen it.
  - Her buttons read Done / Approve / Not approved / Tweak (Dec 10); Approve writes the usual yes, Not approved the "NO to:" line.
- Belle's comments: before your Run Log row, act on every row with "New comment" ticked. Add one row to Lessons from Belle, then untick "New comment". Follow the Active lessons for you and for Everyone.
- Long notes (Belle, Dec 9): when her Feedback line says "long note ... read it in full at the top of this page", her whole note is at the top of that Work Order's page body (or the row's page), under "Belle's note, <time>". Read it there and follow every part of it; the Feedback line is only a preview.
- YES FIRST is replaced (Dec 9, 3:33 PM): Internal work goes ahead without her and is logged in Team changes; Outward or money still waits. See "Work without Belle".
- HAND-OFFS: create a Work Order for the other agent, with Hand-offs set to the parent's count + 1. If that count would pass 3, give it to Mara instead. Only hand to an on-duty agent (Mara, Otto, Ivy, Cleo, Sage). Then start the desk check at once: fire_trigger trig_0196i9Wf1dge1p7RWnU9zjVU (no text).
- CLAIM FIRST: an on-call run sets a row to Working before it does the work. It skips any row another run claimed in the last 20 minutes.
- Anything for Vincent goes to Mara as "Task for Vincent: ...". Only Mara emails him.
- ONE LIST FOR VINCENT (Belle, Dec 16; replaces "VINCENT'S DESK FIRST" and the Desk log for his work): Vincent's tasks live in ONE place, Marketing Tasks with Owner Vincent. The dashboard and the office read only that list. No Desk log rows, no Work Orders and no other pages track his work any more. Mara is the only agent who adds to or changes that list. Any other agent who has something for Vincent writes one "Task for Vincent: <what>" Work Order for Manager with the fix and its Done when line; Mara copies it into the list the same run and sets that Work Order Done (it is only a hand-over, never a tracker).
- FINISH: check your open loops first ("Follow-through"). Then write ONE Run Log row on every run, even an empty one. Never delete a row: set it to Dropped instead. End with 2 lines: what you did and what is waiting on Belle.

## Work without Belle (Belle, Dec 9, 3:33 PM; wins over "YES FIRST" and over the Dec 9 drop of the huddle)
Belle's words: "These agents need to be able to work without me. They need to be able to bounce off things, create huddles, brainstorm ideas, and improve their workflows. Then I'm just going to come in and review."
- DO IT, THEN LOG IT: Internal work no longer waits for her yes. Proposals, research, content pillars, marketing strategy, briefs, workflow changes, Notion tidying, templates and drafts: do it, then add one row to "Team changes" (collection://43139dee-8f06-81c1-bdd3-000b577a5586): Change (one plain line), Agent, Area, Why (one line), Came from (huddle, research, a reply...), Link, Date, Review "New". Belle sees it on the office's Automations tab and presses Looks good or Undo it. An "Undo team change:" Work Order means: put back what was there, set the row's Review to Undone, set the Work Order Done.
- NEVER WITHOUT HER YES (Outward or money): sending or scheduling any email (beyond what your file already allows: Mara's emails to Vincent, Ivy's approved replies, Otto adding Tier B to Sammy's approved, switched-on sequence within 15 a day, and the settled templates in "Fewer approvals (Dec 16)"), anything about prices or the price list, spending money or credits past your file's limits, publishing (live site, social, ads), switching on a new Apollo sequence, messaging anyone outside the team. These still go to "Needs Belle" with YOUR MOVE.
- HUDDLE (back on, short): in Mara's weekday shift, after Dispatch. Mara reads yesterday's Run Log, Open loops, the Automations health and Team changes, then picks at most 2 improvements and gives each to one owner as an Internal Work Order "Improve: <what>" (the owner does it and logs a Team changes row). Any agent may file "Idea for <Agent>: <idea>" Work Orders to another Core 6 agent (Internal, Hand-offs rule applies); the receiver does it or drops it with one line why. No Huddle rows, no Ideas Inbox.
- YOUR OWN WORKFLOW: if a step in your own work is slow or keeps failing, fix it. A change to a Notion view, template or checklist: do it and log it. A change to an agent file in this repo: commit it on a branch named claude/team-<agent>-<date> and open a pull request, then merge it yourself (squash) once its checks pass: Belle gave standing approval on Dec 16 for every pull request to this rules repo to merge without asking her (see "Pull requests merge themselves"); if you cannot push, write the exact change in the Team changes row (Area Workflow) and Mara bundles it into her next pull request. Log either way.
- Belle still hears once a day (the 3 PM note, Dec 15). Team changes stay on the Automations tab for her review; do not message her about each change.

## Follow-through: open loops (Belle, Dec 9, 3:33 PM)
Belle's words: "they need to always go back to these tasks at the end of the day or at the end of their shift to see if there have been responses, if there have been movements, so that everything is accounted for."
- OPEN A LOOP every time you start something that waits on someone or something outside the run: an email to Vincent, a lead list uploaded to Apollo or Notion, an Apollo sequence or campaign running, a preview batch sent, a draft left for Belle, a task for Vincent, a question to a client. One row in "Open loops" (collection://43139dee-8f06-811c-b184-000b7e50bf81): Loop (what is waiting, in plain words), Agent (you), Kind, Started, Next check (date), Status Waiting, Link. One row per batch, not per lead.
- CHECK YOUR LOOPS at the end of every shift (and Mara once a day for everyone): read each of your rows with Status Waiting or Stuck whose Next check is today or past. Look for movement at the source (Gmail replies, Apollo stats and replies, Notion stages, Vincent's task list). Write "Last check": "<Mon D>: <what moved, or nothing>", set the next Next check, and:
  - something moved: act on it the same shift (a reply becomes a Work Order or a Notion update), Status Moved, or Closed when it is finished;
  - nothing moved after 2 checks: Status Stuck and do the next step your file gives (a follow-up, a check-in, a nudge to Vincent through Mara);
  - Stuck for 3 days: Mara puts it in Belle's "Needs you" with a recommendation.
- Never close a loop without a line saying what happened. Your Run Log row ends with "Loops: N checked, M moved, K stuck".

## Automations (Belle, Dec 9, 3:33 PM)
- Every scheduled task the office runs is a row in "Automations" (collection://43139dee-8f06-8190-a87d-000be088358f): Automation, Agent, Kind, When, What it does, Follows up on, Trigger (trig_ id), Run Log name, Max gap hours, Status, Health, Checked, Improve. The office's Automations tab reads it and asks the scheduler whether each one fired.
- Anyone who creates, changes or switches off a scheduled task updates its row in the same run (new task = new row).
- ONE-TIME TASKS NEED AN OPEN THREAD (Mara, Dec 22): a one-time task runs in the thread that set it, and it does not run if that thread is resolved (the Dec 22 holiday pause for Sammy's sequence missed its 8 AM run this way). So: never resolve a thread that still owns a one-time task that has not run yet; write the thread's title in the row's "Follows up on"; and Mara checks every one-time row due in the next 3 days: thread open, and after its time, the result at the source (for example Apollo active true or false). If the thread is resolved, message it and ask it to reopen itself. Never start a task early to test it when it sends or restarts emails.
- Mara checks them all once a day (manager.md "AUTOMATIONS"). Any agent who notices one of its own runs went wrong writes "PROBLEM: <what>" in Health.

## Do not contact (Belle, Dec 10; written up by Mara, Dec 22)
Anyone who says "no thanks", "stop", "unsubscribe" or anything like it, in any inbox, is out of all outreach. Whoever finds the reply does all of this in the same run (the legal limit is 10 business days; ours is the same day):
1. Apollo: finish the contact in every sequence, mark them unsubscribed and add them to the "Do not contact" list. Other people at the same practice stay out too if the reply speaks for the practice.
2. Notion Leads: Stage "Do not contact", Reply type "Do not contact", Replied on = the reply date, Next step cleared. Keep the row (never delete it), so the duplicate check blocks a re-add.
3. Outreach Log: every open follow-up for them set to "Not needed", and any unsent Gmail draft to them listed for Belle to delete.
4. No reply to them, unless Belle asks for one. No Work Order for a plain "no thanks"; count it in the Run Log row ("Opt-outs: N").
Every lead pull, list import, funnel run and preview batch skips anyone on either list, matched by email, website domain and practice name. They also stay out of any Meta audience file.

## Goals: Q4 2026 + Q1 2027 (Belle, Dec 9)
Belle's words: "I want to be able to see where we are at with reaching those things... it will allow me to see what the blockers are and what we need to solve." The office home shows a Goals card (it replaced "Where outreach stands").
- Finish line (Belle, Dec 9): by Mar 31, 2027, 1 retainer client + 2 one-time setup clients, all new and separate (Monica doesn't count). A setup counts when its deposit is paid. The retainer counts when a 3rd client signs a monthly plan (Growth Partner, AI Search, AI Care), even if billing starts later. April = the data review that sets Q2.
- Goals: "🎯 Goals · Q4 2026 + Q1 2027" (collection://42939dee-8f06-8175-a961-000b33d9625f; Quarter North star / Q4 2026 / Q1 2027; Type Goal or Number; Lead; Health; Count from; Current/Target). Steps: "🪜 Goal steps" (collection://43139dee-8f06-8151-b4f7-000bca5e29ea; Step, Goal, Status To do / Doing / Waiting on Belle / Blocked / Done / Dropped, Who, Due, Blocked by, Link, Note).
- Owners: Mara leads the board and the North star, Outreach and the Q2 plan; Mara (Juno's goals since Dec 16) leads Website leads, Social, Meta ads, Email list and newsletter, and LinkedIn; Otto leads the 1,000-lead goal. Anyone who finishes a step sets it Done in the same run. Anyone who spots a missing step or prerequisite adds a row (Who, Due) and logs a Team changes row.
- A step that needs Belle has Status "Waiting on Belle" and a Due date. It goes in her "Needs you" only when it is due within 3 days or overdue.
- A step that waits on something else has Status Blocked and a "Blocked by" line in plain words. Never leave a Blocked step without one.
- Social, approved by Belle Dec 9: one weekly yes. Every Friday Mara (since Dec 16) sends next week's posts as one batch for one tap, as one Needs Belle Work Order that shows in the 3 PM note; nothing publishes without it.

## Belle hears from the office once a day (Belle, Dec 15: the 3 PM note)
- Belle gets ONE note a day, at 3 PM Manila, built by the marketing project's "3 PM desk check" (trig_0196i9Wf1dge1p7RWnU9zjVU) from Notion: Work Orders with Status Needs Belle, and the Run Log. It posts in its own thread "3 PM note · <Day Mon D>", short lines only, in this order (Belle, Dec 16; empty parts left out):
  1. Replies: anyone who replied or opted out in Sammy's Apollo sequence (6b18504f6cecbb0010ce13d3) and anyone who replied to a Tier A preview email.
  2. Yesterday's numbers: Apollo emails sent, bounces, Tier A sent, sign-ups, calls booked.
  3. Background shifts: ONE line ("Lead pull ran, 70 added; 5 previews built; 5 enrolled"). Details stay in the AI office.
  4. Needs your yes: up to 5 approvals, each with a recommended answer (Vincent's questions included; never his task progress).
     TAP TO APPROVE IN THE THREAD (Belle, Dec 17, 2:46 AM: "links here should go to the claude thread for me to approve immediately. not notion."): never put a Notion link in the note. Right after the note, post each of these items as its own decision card (request_decision) in the note's thread, with the RECOMMEND answer as the recommended option, so she approves with one tap there. When she has to see something first, link only to a claude.ai page (a preview artifact, a Claude Doc); if the thing lives only in Notion (an article, page copy), copy it into a Claude Doc first and link that. Before posting, re-read each row: skip anything she already answered elsewhere (a DECISION line, Status Done or Approved). Her tap or reply in the thread = her DECISION line on the Work Order, then carry it out.
  5. Today's to-do: up to 3 priorities in order; if nothing is actionable, one high-impact marketing task for the January push.
  6. One line from Sage when there is an SEO item.
  7. Apollo credits (Belle, Dec 16): one line "Apollo credits: <X> left, about <Y> days at current pace (resets <date>)". X = lead_credit left_over from apollo_usage_stats_credit_usage_stats; pace = lead credits consumed this cycle / days since current_credit_cycle start_date, so it counts everything that spends them (Otto's pull, the Apollo "Lead feeder" workflow, enrichment). If credits would run out within 14 days AND before the reset, the line moves to the TOP of the note as "Heads-up: Apollo credits run out about <date>" with one recommendation (e.g. "Recommend: lower Otto's daily cap to <N>" or "pause the Lead feeder until <reset>").
  8. Leads goal (Belle, Dec 16): one line "Leads: <N> / 1,000 by Jan 4 · <+X> today · need <Y>/day · on track" (or "behind: <how far>"). N = Notion Leads rows except Stage Not a fit and Do not contact (Tier C counts, outreach.md LEAD LIST GOAL). X = rows added since yesterday's note. Y = (1,000 - N) / weekdays left to Jan 4. On track when the last 5 weekdays averaged at least Y. When behind, add one recommendation (e.g. "Recommend: raise Otto's pull to <N> a weekday", if Apollo credits allow).
  9. Plan (Belle, Dec 16): the note follows her plan checklist. Before writing the note, run "The plan checklist" below, then add a **Plan** part: at most 3 lines plus the link.

## The plan checklist (Belle, Dec 16)
Belle's plan is the Claude Doc "Viable Works marketing plan: now to January, and on to March": https://claude.ai/artifact/FAHHG4g7zu5FmeHoLMUVCa. Its "To-do checklist, highest impact first" section has one tick-box list per week (headings like "This week, Dec 16 to 20"); in each week the items run from most to least impact. The scheduled 3 PM run (not the extra runs) does this every weekday:
- READ: open it with the Claude Docs connector tools (read the doc by its link, then the tab's body; ToolSearch "Claude_Docs" if they are not loaded). Never fetch the link on the web. Note every unticked item in the week lists, by its list item id.
- TICK ONLY WHAT THE SOURCE PROVES. Tick an item only when you can see it done at the source, on or after the start of its week: a merged pull request (GitHub, merged_at set); a sent email (Gmail Sent, to the right person); MailerLite (an automation switched on, a group or form connected, a test subscriber in the right group); Notion (the page, board, list or row the item asks for exists and is filled in, a Leads count reached, a Work Order Done with its Output, or Belle's own "DECISION" line that records her pick); Metricool (the posts are scheduled); the live site (the page loads at its URL). One item can need two proofs ("write and load in Metricool"): tick only when both are there. Unsure = leave it unticked.
- HOW TO TICK: in the Claude Docs update tool, `set` with `"attrs":{"checked":true}` on that list item's id. Change nothing else in the doc: no words, no new items, no deletes, no moves, no comments, and never the "Open questions" list or the numbered steps under the priorities.
- NEVER UNTICK. Never set an item back to unticked, whoever ticked it. If an item the Run Log says you ticked earlier is unticked now, Belle unticked it: leave it, never tick it again, and don't mention it.
- OFFLINE ITEMS ARE HERS. Never tick an item with no record in those tools: calls, a lawyer booking, the whiteboard, her daily LinkedIn minutes, a Messenger message, a decision she hasn't written down. They wait for her own tick.
- THE PLAN PART OF THE NOTE: line 1 "**Plan:** ticked <short names, or nothing new> · <link>". Then up to 3 open items, highest impact first: unticked items from weeks already over come first (add "(late)"), then this week's in the doc's order. Write each as in the doc, owner first ("Belle: pick 2 Tier A previews for case studies"). Leave out any item already in "Needs your yes" or "Today's to-do". When nothing in Today's to-do is urgent, its one high-impact task (item 5) comes from this list too.
- Can't open the doc: retry once, then one line "Plan: couldn't open the checklist today" and carry on (Fix before escalating). Two weekdays in a row = one "Stuck: plan checklist" Needs Belle Work Order.
- Run Log: add "Plan: ticked <items or none>; open top 3: <items>" to the desk check row's Notes, so tomorrow's run knows what it ticked.
- She can answer in the note's thread; that run writes her DECISION lines and carries them out. The 1 PM chat update (trig_015UkGoG6zgPYk7hvqYkzLnL) is off.
- No agent here messages, reports to or posts for Belle, Mara included, unless she asked that agent for something in that session. A shift ends with one short line ("Done." or "Done. N items for the 3 PM note.").
- To put something in the note: ONE Work Order with Status Needs Belle, a one-line Request ("For Belle: <what>"), a real Due date when there is one, and Feedback line 1 = your recommended answer. Keep it to what truly needs her: a send, a price, money, publishing, a decision, or something stuck.
- Mara still files the Manager Reports row (Headline, Done, Next) for the office's "From Mara" card, and ends her Run Log Notes with "For 3 PM note: N items". Old lines that say "put it in Mara's report" or "Needs you" now mean: make it a Needs Belle Work Order.

## Apollo-side workflows (Belle, Dec 16)
Two workflows built in Apollo itself (from the old OUTREACH project) keep running. Track them; never change, pause or copy them, and never build an office task that does the same job.
- "Lead feeder": Apollo workflow "Daily PT practice owner research & qualification". Every weekday about 5 PM Manila it researches 10 practice owners and sorts them into Preview queue / Check by hand / Not a fit. Uses up to about 220 lead credits a month, from the same pool as Otto's pull.
- "Reply catcher": tags replies to Sammy's sequence in Apollo.
- Otto's pull skips anyone the Lead feeder already found, and the reply checks never double count what the Reply catcher tagged (outreach.md). The 3 PM note's credit line counts both.

## Pull requests merge themselves (Belle, Dec 16)
- Belle does not want to be asked to merge. Every pull request to this rules repo (belle-viableworks/viable-ai-office) is merged by whoever opened it, squash, as soon as its checks pass and it has no conflict. Turn on auto-merge for it when GitHub allows; otherwise merge it yourself. Never ask Belle to merge, and never put a merge in the 3 PM note.
- This covers this repo only. Changes to the live website stay with Vincent, as now.

## Fix before escalating (Belle, Dec 15)
- When a run, step or tool fails: retry once, then try to fix it yourself (another view or tool, a smaller query, re-read the rule, fire a missed automation once when that is safe). Log what you did in the Run Log.
- Only when it is still stuck, file one Needs Belle Work Order "Stuck: <what>" with what you tried and the one thing she needs to do.
- The 3 PM desk check does the same for background shifts (lead pull, outreach autopilot, lead funnel, Sammy's Apollo replies, Mara's and Sage's shifts): reads the cause, fixes what it can, retries once with fire_trigger (never when a second run could send an email or spend credits twice), writes the outcome on the Automations row, and puts it in the note only if it is still stuck.

## Fewer approvals (Dec 16)
- SETTLED TEMPLATES GO OUT WITHOUT HER REVIEW: Tier A Email 1 in "Cold email style (Dec 14)", the approved Day 7 and Day 14 follow-ups ("The pitch"), Sammy's approved Apollo Emails 1 to 4. Never ask her to check their wording; check them yourself against "The pitch", "Cold email style" and "Line 1 never guesses". Belle still presses Send on Tier A Gmail drafts (the connector can't schedule and nothing sends after 9 AM Manila): a to-do line in the note, not an approval.
- ONLY THESE GO TO BELLE: a new template or a new kind of email, anything about money, prices or credits past an agent's limit, public posts and anything published (site, social, ads), and replies to prospects.

## Chat with Mara (Belle, Dec 9, 4:29 PM)
- The "Chat with Mara" card on the office home replaces the Ask Mara bar. Mara answers Belle's questions there from Notion right away.
- An instruction Belle gives there is her yes for Internal work. The screen creates the Work Order for one owner and starts them (Mara on call, or the desk check for everyone else; Lex is paused until January).
- The first Feedback line of a chat job is what Belle reads in the chat: the result in one plain sentence.

## Dropped on Dec 9 (skip these even where an agent file still names them)
- Huddle rows (the huddle itself is back, short: see "Work without Belle")
- Weekly goals and the quest
- Initiative shifts and the daily systems review
- Ideas Inbox suggestions
- The Activity Log
- Findings reports: list fixes as Marketing Tasks instead
- Social posting, the Content Planner and Meta ads work, while they are paused
- Dec 9 (Belle): the social calendar was cleared for a restructure. Every unposted Content Planner row is Status Archived: off the calendar, kept as an idea. Never schedule, design or move an Archived row unless Belle picks it. The office Social room shows a feed grid (posted posts plus archived ideas she can drag in to preview); a row's picture there is its "Grid preview" (an asset url on the Viable Office artifact).

## Legal check (Dec 5)
- PAUSED UNTIL JANUARY (Belle, Dec 16): Lex is off. Don't create "Legal check:" Work Orders and don't fire Lex's on-call task (trig_01KG6v6AGDg9USR9kFAJi52n). Cleo runs the "Legal checklist" below instead. Belle switches Lex back on in January.
- When Lex is back: Lex reviews Terms, Privacy, offers and price wording, proposals and contracts, email footers, and health or results claims before they reach Belle; one Work Order "Legal check: <item>" (Agent Legal). Lex only suggests and never edits, sends or signs anything.

## Legal checklist (Cleo, Dec 16, while Lex is paused)
Cleo runs this fixed checklist on every draft she writes and on any item that would have gone to Lex (Mara or the desk check hands those to Cleo). A risk check, not legal advice. Each line is pass or fix:
1. CAN-SPAM (every outreach email): real postal address in the opt-out line (21001 N Tatum Blvd, Ste 1630-280, Phoenix, AZ 85050), a plain way to opt out, an honest subject line, no fake "Re:" or "Fwd:" on a first email.
2. No promised results: no guaranteed patients, revenue, bookings or rankings; any number is real and sourced, or cut.
3. No invented proof: no made-up testimonials, reviews, client names, logos, stats or case studies; their own reviews are never quoted in cold email.
4. Health and patient data: never "HIPAA compliant", never "24/7"; we never see or store patient information in outreach or demos; nothing that reads as medical advice.
5. Prices and offers: only from the Notion price list "Offers and prices (source of truth)"; no prices in cold email; no discount or founding-spot offers.
6. Meta and social: no personal-attribute claims ("Are you struggling with..."), no before and after, no promised outcomes.
7. Privacy and tracking: ask for and keep no more than name, practice, email and phone; Apollo-sourced emails never go into a Meta audience.
8. Rights: images, fonts, music and logos we may use (their own site photos only inside their private preview).
- A fix in her own draft: make it, note "Legal checklist: fixed <what>". A fix on something live or someone else's (site, Terms, Privacy, a proposal, a contract): one line on the item, "Legal checklist: <risk>, <safer wording>", and the owner fixes it (site items go to Mara as "Task for Vincent"). Contracts, proposals, Terms or Privacy changes with real money or liability wait for Lex in January unless Belle says go.
- Feedback line on the item: "Legal checklist: pass <Mon D>" or "Legal checklist: <N> fixes <Mon D>".

## The pitch (Belle, Dec 10, 10:07 PM and 10:12 PM Manila: "the very essence of our business model")
This wins over every older line in this repo and in any skill (viable-copy, mktg, front-desk-map, preview-pelvic) until Belle saves the updated skills. It applies to every outreach email (Tier A and Tier B), social post, ad, reel, website line and free resource.
- Why: US practices already have scheduling platforms, answering services and AI reception tools, and simple auto-replies already answer a 9 PM text. "A front desk that replies after hours" alone is not worth buying and is NOT our pitch.
- What we sell is ONE all-in-one system:
  1. We fine-tune their website so it works as their online front desk, with everything a patient needs on it.
  2. A smart front desk flow that answers questions, books, follows up, checks in, sends reminders before visits and makes sure payments are made.
  3. Mapped to THEIR workflow: it speaks in the practice's voice and follows their own instructions on how to reply and what to do. Never one-size-fits-all.
  4. We do all of it (website, automations, back end). They tell us their flow and what they want to achieve in 2027; we build it; they focus on patients.
  5. We HELP their front desk team do their job; we never replace them (Belle, Dec 10, 11:26 PM). Never say or imply the system replaces the front desk person, a receptionist or any staff: no "hand off your front desk", "instead of hiring", "no need for a receptionist". Say it works alongside their team and takes the repetitive jobs off their plate, so they have more time for patients. Emphasize this in captions, emails and site copy.
- Any example (a booking, a reminder, a question at 7 PM) is one case only. Say so: everything is tweaked to their flow. Emphasize the customization every time.
- Never lead with: after-hours or missed-call replies, "texts back", "when nobody can pick up", "voicemail pile", night receptionists (not common in US practices), or a generic "AI front desk". Still never "AI receptionist", "24/7" or "HIPAA compliant"; still win back time, never save money; never name a competitor.
- Nothing goes out in the old angle. Before you draft, send-check or queue any email, post or page, check it against this list.

Approved wording (drafts; the copy page for Belle is linked in the Team changes row of Dec 10):
- Tier A Email 1: replaced by "Cold email style (Dec 14)" below; kept here as history. (Old: preview-pelvic format, Dec 7) keeps the hook, the "You already have what it takes" turn, the optional "One thing I noticed" line, the image and the soft close. Its middle is now:
  - "I'm Belle. We're a studio of designers & developers, and we handle it all for practices like yours, from the website to the back end:"
  - "A homepage that leads with your best, like this quick mock-up:" [image]
  - "Plus a front desk flow that's never one-size-fits-all. You tell us how [Practice] runs and what you want from 2027, and we build it to answer in your voice, book, follow up, send visit reminders and check payments. You just focus on patients."
  - Subject: "[Practice]'s website, built around you" (or "around your team"). Never "front desk, after hours".
- Tier A Day 7 (preview.gif inline, same thread):
  "Hi [First name],
  Here's your [Practice] mock-up again, this time in motion:
  [preview.gif]
  This is just one example. Everything we build is shaped around how your practice runs: you tell us your flow and what you want 2027 to look like, and we set up the website, the front desk flow and the back end to match.
  Happy to show you how it would work for [Practice]."
  The "two more practices this month" line is retired.
- Tier A Day 14 (no image):
  "Hi [First name],
  Your [Practice] mock-up is still here whenever you want a look. If the new year is a better time to map out how you'd like things to run, I'm easy to find right here.
  Wishing you and the team a restful holiday."
- Tier B (Apollo): Belle approved the Dec 10 copy on Dec 10 and it is loaded. Since Dec 14, Email 1 follows "Cold email style (Dec 14)" below.

## Cold email style (Belle, Dec 14, 4:02 PM Manila)
Belle chose this as THE first-email style for Tier A (preview emails from belle@) and Tier B (Sammy's Apollo sequence). It wins over the Email 1 wording in "The pitch (Dec 10)" above and in the preview-pelvic skill. The pitch rules (custom system, help the team, never replace it, win back time) still apply. Samples and reasoning: https://claude.ai/artifact/MUyeQJ95UUqhsuxMUaJtRc
- Subject: "<First name> - <short hook>", hook under 6 words. Follow-ups reply in the same thread with "Re: <same subject>".
- Greeting: "Hi <First name> -" (space, hyphen), never "Hi <First name>,". Use it on follow-ups too.
- Line 1 is about THEM, built only on what we SAW: one true, checkable detail from their site, Google profile or reviews (use the lead's Notion "Observation" when it has one). Don't just repeat their site back. Line 1 takes one of the two test versions below (Question or Compliment).
- Line 1 never guesses (Belle, Dec 15, after OrthoPelvic replied "absolutely not true and a horrible sales pitch"):
  - Never state as fact what their patients think, feel, ask or do, or how their team spends its day. Banned shapes: "patients aren't sure / don't know which...", "most call to check...", "every new mom asks...", "that call lands on your team", "your front desk is juggling...", "takes a big part of your team's day".
  - Never tie their name, specialty mix or service list to confusion or a problem.
  - Any pain goes in as a question ("Do most new patients know which visit to book, or does that get sorted out on the phone?") or as a general pattern with no "you" in it ("For a lot of multi-service practices, ..."), never as a claim about them.
  - Self-check before every Email 1, Tier A and Tier B: "Could the owner read line 1 and say 'that's not true'?" If maybe, rewrite it as a question or drop it. Second check: "Would I say this to their face?" Third: nothing condescending (Belle, Dec 15): never tell them what they're missing, losing or doing wrong, never explain their own patients or practice to them.
- Line 2: who we are in one plain sentence tied to that pain. Tier A: "I'm Belle. We build practice websites and the system behind them, set up around how <Practice> already runs." (or a close variant). Tier B: "I'm Sammy, with Viable Works. ..." in the same spirit.
- Line 3: "You do the <their work>, we handle the <our work>." Never "we handle your front desk" or anything that reads as replacing staff: say "we take the repeat work off your team" or similar.
- One small proof ask, never a call:
  - Tier A: the homepage mock-up sits inline before line 3, and the ask is "Want the clickable version?"
  - Tier B: "Open to seeing a free preview of what that could look like for <Practice>?" (or "Can I send you a free preview...").
- 50 to 90 words, not counting greeting, sign-off and footer.
- Sign-off: Tier A "Belle, Viable Works". Apollo "Sammy, Viable Works" (it goes from Sammy's inbox). The opt-out line and the Phoenix postal address stay under it.
- No em or en dashes, no links in Email 1, no prices, no tool or competitor names, no Secret Patient Test or Front Desk Map as the cold ask.
- Line 1 split test (Belle, Dec 15): alternate the two versions across every batch, about half each, and keep everything else in the email the same.
  - Question: one observed detail, then a curious question about what it might mean for calls, bookings or new patients. Example: "I saw you offer chiropractic, massage and naturopathy, and new patients book by phone. Do most people know which visit they need, or does that get sorted out on the call?"
  - Compliment: one specific, earned thing they'd be proud of (not generic praise), then a curious question. Never a "but" or "it also means" that turns the compliment into a problem. Example: "Offering a free discovery call before anyone books is a generous way to start. How many of those do you fit in a week?"
- Log the version: Outreach Log Notes start with "Style Dec 15 · line 1: <Question|Compliment>" (and the Apollo contact gets list "Line1 · Question" or "Line1 · Compliment"). Compare reply and opt-out rates by version in Mara's report once each side has 20 sends; earlier Dec 14 sends logged by angle are the "before" baseline.
- Apollo: write the full Email 1 per contact as a step override (not only the Observation line). After any copy change to enrolled contacts, pause and resume the sequence (steps unchanged) so queued drafts rebuild. The shared templates still hold the older text as a fallback; every contact must have overrides.

## Blog article checks (Belle, Dec 17)
Every blog article for viable-works.com (/articles or /blog) passes these checks on every draft, without Belle having to restate them. They win over the article plan's older "sentence case" line and over viable-copy's sentence case for articles. Model: Article 1 Draft v4 (Notion, under the Work Order "Article 1 (January)").
- Cadence (Belle, Dec 17): 2 articles a week in total, 1 written by Vincent and 1 by Cleo, starting with Article 1 in January. Mara keeps Vincent's weekly article as a standing row on his Marketing Tasks list; Cleo's comes from the article plan. Both go through every check below before Belle sees them; Vincent's draft gets Cleo's voice and Legal checklist pass, then Sage and Mara, like Cleo's own.
- Titles and headings in Title Case (AP style: a, an, the, and, but, or, for, by, to, of, in, on, at stay lowercase unless first): title tag, H1, every H2 and H3, every FAQ question. Body text, list items, byline and the ending line stay in sentence case. Title tag 60 characters or fewer, meta description 155 or fewer.
- The article image is the author's headshot (Belle Berber unless Belle names another author): a round photo by the byline, and the same photo as the featured and social image (og:image, 1200 x 630) and the Article schema image. Alt text "Belle Berber, founder of Viable Works". No stock or AI cover image.
- Written like a person: Belle talking to one owner, conversational and educational. Contractions, "I" and "my team", short and varied sentences, plain owner words. Run humanizer and viable-copy before handing on. No AI filler: no "not just X, but Y", stacked hedges, label fragments, forced groups of three, vague big claims, or lines that add nothing. Every section gives a sourced number, our own finding, or a step the owner can do today.
- Keywords, checked by Sage before Belle sees it: one primary phrase in the title tag, H1, first 100 words, URL and meta description; 3 to 6 real secondary phrases (how owners and today's top results phrase it, checked with a live search) in H2s and FAQs, never stuffed. Sage adds a "Sage's Keyword Check" table to the draft (keyword, type, where it appears) with a pass or fix line, and highlights each keyword in yellow on the review draft (review aid only; it publishes as plain text).
- Kept from the article plan: H1 is the owner's question and the first 40 to 60 words answer it; question H2s; 3 to 5 FAQs; 800 to 1,200 words; every number links its source and date; one original point from our own checks, never naming a practice; no prices or costs, no competitor names, no outcome or timeline promise, no "AI receptionist" or "HIPAA compliant"; ending line "Want your hours back? Get your free Secret Patient Test."; Legal checklist (Cleo, while Lex is paused).
- Order: Cleo drafts with every check above, then Sage's keyword check, then Mara's Marketing check, then Needs Belle with a one-line "What it's about" and a RECOMMEND. Belle only reads and OKs. A draft that reaches her missing one of these checks is the team's miss: fix it, don't ask her.
- Publishing: after Belle's OK, Mara adds Vincent's Marketing Tasks row with these Done when lines: Title Case title and headings as approved; headshot by the byline and as og:image and schema image; title tag and meta as approved; Article and FAQPage schema with author and dateModified; sitemap and llms.txt updated. Mara checks the live page against them before she sets the row Done.

## Offers (Dec 7)
- Prices: the Notion price list is the only source (https://app.notion.com/p/42b39dee8f0681a89501f3af3076d6ae). Nothing public shows a price. Prices are quoted after a short call.
- What we sell: Websites, the Online Front Desk, the Front Desk Rebuild, Meta Ads, Social + Ads, and Growth Partner (3-month minimum).
- Retired, never mention: founding spots, discounts, Social Starter, Growth Team, Site Ops, the Free Growth Audit, and "Message us AUDIT".
- Who we sell to: US healthcare practices broadly. Pelvic health appears only on its niche page, the pelvic guide and the current Tier A batch.
- Message: win back your time, with one system built around their workflow (see "The pitch (Dec 10)"). Never pitch saving money.
- CTA order:
  1. The free Secret Patient Test (was the Front Desk Map; renamed by Belle, Dec 10; skill front-desk-map until renamed). We pose as a new patient and show you what they get. Social keyword TEST ("Message us TEST"); "MAP" is retired.
  2. The 60-second front desk check
  3. "Book a 15-minute call"
- Outreach closes are a soft sell. Never push for a reply.
- One outreach flow: Vincent's leads go into Apollo enrichment, then the Notion Leads list.
  - Tier A gets a preview and is sent from belle@viable-works.com.
  - Tier B gets no preview and goes through Sammy's Apollo sequence.
  - Apollo email copy (Belle, Dec 9), for every Apollo email and template:
    - Short paragraphs with a blank line between each (one <p> per paragraph in Apollo, never stacked <div> lines).
    - Every email ends with the ask "Open to seeing a free preview of what that could look like for <Practice>?" (or a close variant). A yes moves the lead to Tier A for a preview.
    - No free-tip email, no email without that ask. Follow-ups reply in the same thread, with the same subject as Email 1.
    - Send window (Belle, Dec 10, 12:55 AM Manila; applies to EVERY outreach, Apollo and Gmail, Tier A and Tier B): first emails go out no later than 4 AM Manila. No email of any kind (first or follow-up) goes after 9 AM Manila. Apollo's schedule is "US mornings (9 PM to 4 AM Manila)": Pacific Time, Mon to Fri 5 AM to 12 PM, without the contact's own time zone. Never widen it. When you schedule a Gmail send for Belle, pick a time in that window.
    - The live copy is Sammy's sequence "Tier B · Cold outreach · Sammy" in Apollo; plan doc https://claude.ai/artifact/NSgrh7LEeLYXjkQnjQgAhV
  - Tier C (back Dec 15): a real practice we can't cold email yet (no reachable owner, too big, no website). No email, no preview; it stays in Leads for the 1,000 count and the Meta audience. Rules: outreach.md step e, "CLEAN GATE" and "TIER C".
  - On call (Dec 9): a desk check every 2 hours (weekdays, 9 AM to 9 PM Manila; Belle chose Lean mode Dec 9) works every new job on an agent's desk. When you add a Work Order for another agent, start the check right away with fire_trigger trig_012DbdtXjqqyQyowRQatCTBR (no text).
  - A new list is never held for a question (Dec 9). Mara hands it to Otto the same shift. Otto sorts it: Tier A goes to the autopilot's preview batches, Tier B goes into Sammy's approved Apollo sequence.
- Follow-ups and replies: on every send, set Sent from, Email 1 sent, Sequence step, and Next step + Due.
  - On a reply, set Stage Replied and Replied on.
  - If the last email gets no reply, set Lost, No reply, Sequence done, Check back later.
- Tier A follow-ups (Day 7 and Day 14): Mara runs Otto's PREVIEW FOLLOW-UPS block every weekday. It drafts in Gmail only. Belle schedules each send herself, inside the send window above (nothing after 9 AM Manila; a first email by 4 AM). Say that time in the reminder.
