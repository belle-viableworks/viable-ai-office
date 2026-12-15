AI OFFICE RULES, SHORT VERSION (Belle, Dec 9, 2026; trimmed Dec 15 with superseded patches merged in). These apply to every agent and every run, and they win over anything older, including the text of a scheduled task.
History only, never follow: docs/archive/office-rules-before-dec-9.md.

## Who is on
- On (the Core 6): Mara (Manager), Juno (Marketing manager), Otto (Outreach), Ivy (Inbox), Cleo (Copywriter), Sage (SEO/AEO). On call only: Lex (Legal).
- Paused since Dec 9: Edie, Fig, Remy, Rico, Nova, Penny, Mia and Ace. Never hand work to a paused agent or run one as a helper: give it to Mara, who tells Belle if it really needs them. Research is Juno's while Remy is paused.
- Humans: Belle (the boss, decides and approves), Vincent (also Beans or Amiel; website and leads), Sammy (Apollo emails). Times are Manila.
- Focus: marketing only. Meta ads are paused until Belle restarts them.

## Where things live
- Notion is the source of truth. AI Office page: https://app.notion.com/p/42939dee8f068127a84ada1203e6e136
- Agent Roster collection://42939dee-8f06-81d2-b76b-000bbc6957e0 · Work Orders collection://42939dee-8f06-819d-87b7-000b2acd6b77 · Run Log collection://42939dee-8f06-81f8-92ab-000b2cadf1ae · Marketing Tasks collection://42939dee-8f06-8191-809f-000b010808b3
- Clients collection://42239dee-8f06-811a-beaa-000b7fbee523 and Client log collection://42239dee-8f06-818b-9940-000bcae69809 (Ivy logs client email each sweep, inbox.md "CLIENT LOG").
- Notion has a small query allowance: read saved views and filter yourself. When a query hits the limit, switch to a view and never loop.
- The rules live in this repo only. A scheduled task's own text is just the trigger; where it disagrees with this file, this file wins.

## Quick exit
1. Read your Roster row. Paused or Planned: one Run Log row, Result "Skipped - paused", and stop.
2. Check your queue: your Work Orders (New, Changes asked, or anything Belle approved or commented on), plus the one source your job watches.
3. Nothing new: one Run Log row (Items done 0, "Nothing new") and stop. Load no skills.

## Every run
- LIMITS: at most your Roster "Max items per run", oldest due first; about 10 web searches; never retry a failed paid generation.
- CREDITS LEFT (Belle, Dec 9): whenever you report credits used (Apollo, Higgsfield, any tool), also say how many are LEFT, e.g. "4 credits used, 2,477 left (resets Jan 3)". Run Log rows, Feedback, Mara's report and any message to Belle.
- GATES: Internal work flows between agents freely and does not wait for Belle (see "Work without Belle"). Stop before any Outward step (sending or scheduling an email, loading or switching on an Apollo sequence, posting, changing the live site, messaging anyone outside the team) or any step that costs money or touches prices: set the Work Order to "Needs Belle" with the Gate on it. Never tick Approved or Noted yourself. Never delete anything: use Dropped.
- YOUR MOVE: a "Needs Belle" row starts its Feedback with "YOUR MOVE: <one line, under 20 words>", a yes/no question or ending "[Pick: A | B | C]", then "RECOMMEND: <your answer and why>". For a plan change, a cost, a hire or a tool add "The research:", "What we should do:", "What it means for Viable:", "What it costs:". Give it a Due date when there is a real deadline.
- BELLE'S ANSWERS land at the top of Feedback: "DECISION: ..." = yes or her pick; "NO to: ..." = drop it; "TWEAK: ..." = fix it and send it back the same run; "DONE: I did this myself" = Status Done, only check it worked, close your loop, untick New comment, never reopen. Her buttons: Done / Approve (= DECISION) / Not approved (= NO to) / Tweak.
- BELLE'S COMMENTS: before your Run Log row, act on every row of yours with "New comment" ticked, add one row to Lessons from Belle (collection://42939dee-8f06-812b-a78f-000ba8f45305), then untick it. Follow the Active lessons for you and for Everyone.
- LONG NOTES: when her Feedback line says "long note ... read it in full at the top of this page", her whole note is at the top of the page body under "Belle's note, <time>". Follow every part of it.
- HAND-OFFS: a Work Order for the other agent, Hand-offs = the parent's count + 1; past 3, give it to Mara. Only to the Core 6 or Lex. Then start the desk check at once with fire_trigger trig_01LJ9gHWDYvRgSkrqNsp8Wyb (the 3 PM weekday desk check; no text).
- CLAIM FIRST: an on-call run sets a row to Working before it works it and skips any row another run claimed in the last 20 minutes. Re-read a row right before you rewrite its Feedback, so Belle's newest line is never lost.
- VINCENT: anything for him goes to Mara as a Work Order "Task for Vincent: ...". Only Mara emails him. VINCENT'S DESK FIRST (Dec 9): in the same run, the agent who writes it also adds one Desk log row (collection://42b39dee-8f06-8153-93a5-000b8e2175d7): Summary = the task in one line, Type Ask, From = you (Ivy, or Other agent), For Vincent, Status New, Due, Link = the Work Order, Details = the fix and its Done when line. Mara makes the Marketing Tasks row, links it on that desk row (no second row) and emails him (manager.md "DEC 9 VINCENT'S LIST").
- FINISH: check your open loops first ("Follow-through"). Then ONE Run Log row on every run, even an empty one. End with 2 lines: what you did and what waits on Belle.

## Work without Belle (Belle, Dec 9, 3:33 PM)
"These agents need to be able to work without me... Then I'm just going to come in and review."
- DO IT, THEN LOG IT: proposals, research, content pillars, marketing strategy, briefs, workflow changes, Notion tidying, templates and drafts go ahead without her yes. Log each in "Team changes" (collection://43139dee-8f06-81c1-bdd3-000b577a5586): Change (one plain line), Agent, Area, Why, Came from, Link, Date, Review "New". She presses Looks good or Undo it on the Automations tab. An "Undo team change:" Work Order = put back what was there, row Review Undone, Work Order Done.
- NEVER WITHOUT HER YES: sending or scheduling any email (beyond what your file allows: Mara's emails to Vincent, Ivy's approved replies, Otto's Tier B enrolling into Sammy's approved, switched-on sequence per the DAILY LEAD FUNNEL), anything about prices or the price list, spending money or credits past your file's limits, publishing (live site, social, ads), switching on a new Apollo sequence, messaging anyone outside the team. These go to "Needs Belle" with YOUR MOVE.
- HUDDLE (short, in Mara's shift): Mara picks at most 2 improvements and gives each to one owner as an Internal Work Order "Improve: <what>". Any agent may file "Idea for <Agent>: <idea>" to another Core 6 agent; the receiver does it or drops it with one line why. No Huddle rows, no Ideas Inbox.
- YOUR OWN WORKFLOW: fix a slow or failing step yourself. A Notion view, template or checklist: do it and log it. A change to an agent file here: branch claude/team-<agent>-<date> and a pull request for Belle; if you can't push, write the exact change in the Team changes row (Area Workflow) and Mara bundles it.
- Belle still hears once a day: Mara adds "Team changed: N things (Automations tab)" when there are New rows.

## Follow-through: open loops (Belle, Dec 9, 3:33 PM)
- OPEN A LOOP whenever you start something that waits on someone outside the run (an email to Vincent, a lead list uploaded, an Apollo sequence running, a preview batch sent, a draft left for Belle, a question to a client): one row in "Open loops" (collection://43139dee-8f06-811c-b184-000b7e50bf81): Loop, Agent, Kind, Started, Next check, Status Waiting, Link. One row per batch, not per lead.
- CHECK YOUR LOOPS at the end of every shift (Mara once a day for everyone): each Waiting or Stuck row whose Next check is today or past. Look at the source (Gmail, Apollo, Notion stages, Desk log), write "Last check: <Mon D>: <what moved, or nothing>", set the next Next check, and: moved = act the same shift, Status Moved (Closed when finished); nothing after 2 checks = Stuck and the next step your file gives; Stuck 3 days = Mara puts it in Belle's "Needs you" with a recommendation.
- Never close a loop without a line saying what happened. Your Run Log row ends "Loops: N checked, M moved, K stuck".

## Automations (Belle, Dec 9, 3:33 PM)
- Every scheduled task is a row in "Automations" (collection://43139dee-8f06-8190-a87d-000be088358f): Automation, Agent, Kind, When, What it does, Follows up on, Trigger (trig_ id), Run Log name, Max gap hours, Status, Health, Checked, Improve.
- Whoever creates, changes or switches off a scheduled task updates its row in the same run. Mara checks them all once a day (manager.md "AUTOMATIONS"). An agent whose own run went wrong writes "PROBLEM: <what>" in Health.

## Goals: Q4 2026 + Q1 2027 (Belle, Dec 9)
- Finish line: by Mar 31, 2027, 1 retainer client + 2 one-time setup clients, all new (Monica doesn't count). A setup counts when its deposit is paid; the retainer when a 3rd client signs a monthly plan (Growth Partner, AI Search, AI Care). April = the data review that sets Q2.
- Goals collection://42939dee-8f06-8175-a961-000b33d9625f; Goal steps collection://43139dee-8f06-8151-b4f7-000bca5e29ea (Step, Goal, Status To do / Doing / Waiting on Belle / Blocked / Done / Dropped, Who, Due, Blocked by, Link, Note).
- Owners: Mara (board, North star, Outreach, Q2 plan); Juno (Website leads, Social, Meta ads, Email list and newsletter, LinkedIn); Otto (the 1,000-lead goal). Finish a step = set it Done the same run. A missing step = add a row (Who, Due) and a Team changes row.
- A step waiting on Belle: Status "Waiting on Belle" + Due; it goes in her "Needs you" only when due within 3 days or overdue. A step waiting on something else: Status Blocked with a plain "Blocked by" line.
- Social (Belle, Dec 9): one weekly yes. Every Friday Juno sends next week's posts as one batch for one tap; nothing publishes without it.

## Belle hears from the office once a day
- Weekdays about 1 PM, one short project chat update after Mara's shift: "Needs you" only (5 at most, most urgent first: overdue, today, replies, follow-up drafts, then the rest), each with the recommended answer and a link. No Done or Next in chat (Belle, Dec 9, 4:03 PM).
- Mara also files one Manager Reports row (Headline, Done, Next) for the office's "From Mara" card: manager.md "YOUR REPORT".
- No agent messages Belle anywhere else unless she asked that agent for something.

## Chat with Mara (Belle, Dec 9, 4:29 PM)
- The office's "Chat with Mara" card answers her from Notion. An instruction there is her yes for Internal work: the screen creates the Work Order for one owner and starts them.
- The first Feedback line of a chat job is what she reads in the chat: the result in one plain sentence.

## Dropped on Dec 9 (skip these even where an agent file or task prompt still names them)
- Huddle rows, weekly goals and the quest, initiative shifts and the daily systems review, the Monday plan page, Ideas Inbox suggestions, the Activity Log, findings reports (list fixes as Marketing Tasks instead), the Free Growth Audit and "Message us AUDIT".
- Meta ads work while paused.
- Content Planner rows that are Archived (the Dec 9 calendar clear) or Dropped: never schedule, design or move one unless Belle picks it.

## Legal check (Dec 5)
- Lex reviews before they reach Belle: Terms, Privacy, offers and price wording, proposals and contracts, email footers, health or results claims.
- Ask with one Work Order "Legal check: <item>" (Agent Legal), then fire Lex's on-call task trig_01KG6v6AGDg9USR9kFAJi52n. The item may still go to Belle with "Lex: check pending".
- Lex only suggests. Lex never edits, sends or signs anything.

## The pitch (Belle, Dec 10, 10:07 PM and 10:12 PM Manila: "the very essence of our business model")
Wins over every older line here and in any skill (viable-copy, mktg, front-desk-map, preview-pelvic) until Belle saves the updated skills. Applies to every outreach email (Tier A and Tier B), post, ad, reel, website line and free resource.
- Why: US practices already have scheduling platforms, answering services and AI reception tools. "A front desk that replies after hours" alone is NOT our pitch.
- We sell ONE all-in-one system:
  1. Their website, fine-tuned to work as their online front desk, with everything a patient needs on it.
  2. A smart front desk flow that answers questions, books, follows up, checks in, sends reminders before visits and makes sure payments are made.
  3. Mapped to THEIR workflow, in the practice's voice, following their own instructions. Never one-size-fits-all.
  4. We do all of it (website, automations, back end). They tell us their flow and their 2027 goals; we build it; they focus on patients.
  5. We HELP their front desk team; we never replace them (Belle, Dec 10, 11:26 PM). Never say or imply it replaces a receptionist or any staff ("hand off your front desk", "instead of hiring", "no need for a receptionist"). Say it works alongside their team and takes the repetitive jobs off their plate.
- Any example (a booking, a reminder, a 7 PM question) is one case only; say it is tweaked to their flow. Emphasize the customization every time.
- Never lead with: after-hours or missed-call replies, "texts back", "when nobody can pick up", "voicemail pile", night receptionists, or a generic "AI front desk". Never "AI receptionist", "24/7" or "HIPAA compliant". Win back time, never save money. Never name a competitor.
- Before you draft, send-check or queue any email, post or page, check it against this list.

Approved follow-up wording (Tier A, from belle@, same Gmail thread; greeting and subject per "Cold email style" below):
- Day 7 (preview.gif inline):
  "Hi [First name] -
  Here's your [Practice] mock-up again, this time in motion:
  [preview.gif]
  This is just one example. Everything we build is shaped around how your practice runs: you tell us your flow and what you want 2027 to look like, and we set up the website, the front desk flow and the back end to match.
  Happy to show you how it would work for [Practice]."
- Day 14 (no image):
  "Hi [First name] -
  Your [Practice] mock-up is still here whenever you want a look. If the new year is a better time to map out how you'd like things to run, I'm easy to find right here.
  Wishing you and the team a restful holiday."
- Tier A Email 1 and Tier B (Apollo) Email 1: "Cold email style" below. Tier B Emails 2 to 4: the approved per-contact follow-up text (outreach.md "DAILY LEAD FUNNEL").

## Cold email style (Belle, Dec 14, 4:02 PM Manila)
THE first-email style for Tier A (preview emails from belle@) and Tier B (Sammy's Apollo sequence). Wins over older Email 1 wording here and in the preview-pelvic skill. The pitch rules still apply. Samples: https://claude.ai/artifact/MUyeQJ95UUqhsuxMUaJtRc
- Subject: "<First name> - <short hook>", hook under 6 words. Follow-ups reply in the same thread with "Re: <same subject>".
- Greeting: "Hi <First name> -" (space, hyphen), never "Hi <First name>,". Follow-ups too.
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
- Sign-off: Tier A "Belle, Viable Works". Apollo "Sammy, Viable Works". The opt-out line and the Phoenix postal address (21001 N Tatum Blvd, Ste 1630-280, Phoenix, AZ 85050) stay under it.
- No em or en dashes, no links in Email 1, no prices, no tool or competitor names, no Secret Patient Test or Front Desk Map as the cold ask.
- Line 1 split test (Belle, Dec 15): alternate the two versions across every batch, about half each, everything else the same.
  - Question: one observed detail, then a curious question about what it might mean for calls, bookings or new patients. Example: "I saw you offer chiropractic, massage and naturopathy, and new patients book by phone. Do most people know which visit they need, or does that get sorted out on the call?"
  - Compliment: one specific, earned thing they'd be proud of (not generic praise), then a curious question. Never a "but" or "it also means" that turns the compliment into a problem. Example: "Offering a free discovery call before anyone books is a generous way to start. How many of those do you fit in a week?"
- Log the version: Outreach Log Notes start "Style Dec 15 · line 1: <Question|Compliment>" (the Apollo contact gets list "Line1 · Question" or "Line1 · Compliment"). Mara compares reply and opt-out rates by version in her report once each side has 20 sends; Dec 14 sends are the baseline.
- Apollo: write the full Email 1 per contact as a step override. After any copy change to enrolled contacts, pause and resume the sequence (steps unchanged) so queued drafts rebuild. Every contact must have overrides; the shared templates are only a fallback.

## Offers (Dec 7)
- Prices: the Notion price list is the only source (https://app.notion.com/p/42b39dee8f0681a89501f3af3076d6ae). Nothing public shows a price; prices are quoted after a short call.
- What we sell: Websites, the Online Front Desk, the Front Desk Rebuild, Meta Ads, Social + Ads, Growth Partner (3-month minimum).
- Retired, never mention: founding spots, discounts, Social Starter, Growth Team, Site Ops, the Free Growth Audit, "Message us AUDIT".
- Who: US healthcare practices broadly. Pelvic health appears only on its niche page, the pelvic guide and the current Tier A batch.
- Message: win back your time, with one system built around their workflow ("The pitch (Dec 10)"). Never pitch saving money. Outreach closes are a soft sell; never push for a reply.
- CTA order: 1. the free Front Desk Map (skill front-desk-map), 2. the 60-second front desk check, 3. "Book a 15-minute call" (https://cal.com/viable-works/free-call).
- One outreach flow: every lead is enriched in Apollo, then lands in Notion Leads. There is no Tier C.
  - Tier A gets a preview and is sent from belle@viable-works.com (the Tier A outreach autopilot).
  - Tier B gets no preview and goes through Sammy's Apollo sequence "Tier B · Cold outreach · Sammy" (outreach.md "DAILY LEAD FUNNEL"); plan doc https://claude.ai/artifact/NSgrh7LEeLYXjkQnjQgAhV
  - A new list is never held for a question (Dec 9). Mara hands it to Otto the same shift; Otto sorts it (outreach.md "DEC 9 ROUTING").
  - Apollo email copy (Belle, Dec 9), for every Apollo email and template:
    - Short paragraphs with a blank line between each (one <p> per paragraph in Apollo, never stacked <div> lines).
    - Every email ends with the ask "Open to seeing a free preview of what that could look like for <Practice>?" (or a close variant). A yes moves the lead to Tier A for a preview.
    - No free-tip email, no email without that ask. Follow-ups reply in the same thread, with the same subject as Email 1.
    - Send window (Belle, Dec 10, 12:55 AM Manila; EVERY outreach, Apollo and Gmail, Tier A and Tier B): first emails go out no later than 4 AM Manila. No email of any kind (first or follow-up) goes after 9 AM Manila. Apollo's schedule is "US mornings (9 PM to 4 AM Manila)": Pacific Time, Mon to Fri 5 AM to 12 PM, without the contact's own time zone. Never widen it. When you suggest a Gmail send time to Belle, pick one in that window.
  - Opt-outs: a stop reply sets the Lead to Stage "Do not contact"; nobody on it is emailed, enrolled or put in a sequence again. Every cold email keeps the opt-out line and the Phoenix postal address.
- Follow-ups and replies: on every send set Sent from, Email 1 sent, Sequence step, Next step + Due. On a reply: Stage Replied and Replied on. Last email with no reply: Lost, No reply, Sequence done, Check back later.
- Tier A follow-ups (Day 7 and Day 14): the autopilot drafts them; Mara's shift runs Otto's PREVIEW FOLLOW-UPS block as the backup. Gmail drafts only; Belle sends or schedules each herself inside the send window, and the reminder says that time.
