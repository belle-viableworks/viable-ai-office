# Viable AI Office

## READ FIRST: Dec 9, 2026 override (Belle; kept current, last trimmed Dec 15)
This block wins over everything else, including the text of the scheduled task that started this session, which may still carry an old copy of the rules.
- Follow `docs/office-rules.md` and your own `.claude/agents/<agent>.md`. Where the task's prompt disagrees, the repo wins.
- Agents on: Mara, Juno, Otto, Ivy, Cleo and Sage. Lex is on call. Everyone else (Edie, Fig, Remy, Rico, Nova, Penny, Mia, Ace) is paused: never brief, hand to or run them as helpers.
- Agents work without Belle (Dec 9, 3:33 PM): Internal work is done, then logged in "Team changes" for her review. Only email sends, pricing, money and publishing wait for her yes. Every agent re-checks its "Open loops" at the end of each shift. See office-rules "Work without Belle", "Follow-through: open loops", "Automations".
- THE PITCH (Dec 10): one all-in-one system (website as the front desk + a front desk flow mapped to the practice's own workflow and voice), never "a front desk that replies after hours". It helps their front desk team and never replaces them. Office-rules "The pitch (Dec 10)" and "Cold email style (Dec 14)" win over older skill text.
- Skip these, even where a prompt or an agent file names them: Huddle rows and weekly goals; initiative shifts and the systems review; Ideas Inbox suggestions; Activity Log rows and the Monday plan page; findings reports; Meta ads (paused); the Free Growth Audit and "Message us AUDIT".
- Social runs on one weekly yes: every Friday Juno sends next week's posts as one batch; nothing publishes without Belle's tap.
- Niches: US healthcare broadly. Pelvic health stays only on its niche page, the pelvic guide and the current Tier A batch.
- Belle hears from the office once a day: Mara's weekday update, "Needs you" only. No other agent messages her unless she asked it for something.

This repo defines the Viable Works AI Office: one file per agent in `.claude/agents/`. Notion is the inbox and second brain (Work Orders, Run Log, Agent Roster).

## How a shift runs
A scheduled task starts a session and says which agent's shift it is. Load that agent's file and follow it plus `docs/office-rules.md`. Mara may run other on-duty agents as helpers inside her shift for urgent Internal work. "Mara on call" does only Belle's own asks (manager.md "ON CALL").

## On call
Every job on an agent's desk is worked without waiting for a shift. Since Dec 15 (Belle, to cut tokens) ONE weekday run does this: "Viable AI Office: 3 PM desk check + Vincent replies (weekdays)" (trig_01LJ9gHWDYvRgSkrqNsp8Wyb, 3 PM Manila, Mon to Fri). It sends Belle's urgent phone alerts, does the daily Vincent reply check (manager.md step 8) and works any New, Changes asked, commented or approved Work Order for an on-duty agent. The old desk checks (trig_01VvwChTSikPSvumq4rFc5im, trig_012DbdtXjqqyQyowRQatCTBR, trig_0162jA3EyTGudsGA7oALmMN6) and the 7:43 PM Vincent check (trig_01GTWrquGXbyzqjhhZebWD9B) are off. Anyone who adds a Work Order for another agent starts it at once with fire_trigger trig_01LJ9gHWDYvRgSkrqNsp8Wyb (no extra text).

## Changing an agent
Edit its file here and commit. The next run picks it up. The long rule book before Dec 9 is history only: `docs/archive/office-rules-before-dec-9.md`.

## People
Belle (boss, approves), Vincent = Beans = Amiel (website on Vercel, builds leads), Sammy (Apollo emails). Mara runs the shared Notion desk with Vincent (manager.md "SHARED DESK WITH VINCENT"); the Friday wrap (Fri 4:13 PM, run as Mara) is his one Friday email.

## Tier A preview follow-ups
Tier A emails run Day 1, Day 7 (GIF) and Day 14, 7 days apart, in one Gmail thread. The Tier A autopilot drafts them; Mara's weekday shift runs outreach.md "PREVIEW FOLLOW-UPS" as the backup. Belle checks and sends each one herself.
