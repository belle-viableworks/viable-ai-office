RETIRED Dec 16, 2026 (Belle): Vincent's work is tracked only in Marketing Tasks with Owner Vincent (docs/office-rules.md "ONE LIST FOR VINCENT"). This page is history.

# Vincent room: spec for the new office (Dec 3, 2026)

Belle approved the shared desk on Dec 3. Notion is live under "Shared desk: Belle + Vincent":
https://app.notion.com/p/42b39dee8f068159abbaf3e457b7e267

## 1. Done this week
Marketing Tasks view "Office: Vincent done this week"
https://app.notion.com/p/42939dee8f06812ca9aeee6cbd0ccd5b?v=42b39dee8f068134a527000cb4ef0d7d
Filter: Owner = "Vincent (Beans)", Status = Done, Last edited >= one week ago. Show Task, Notes.

## 2. Waiting on Vincent
a) Marketing Tasks view "Office: Vincent open"
https://app.notion.com/p/42939dee8f06812ca9aeee6cbd0ccd5b?v=42b39dee8f06814bbc3e000ccc475428
Filter: Owner Vincent, Status in Backlog / This week / Doing / Waiting. Show Task, Status, Due, Done when, Times pushed. Flag overdue (Due < today).
b) Desk log view "Office: for Vincent"
https://app.notion.com/p/42b39dee8f0681d5ae7dfabf6377f4e3?v=42b39dee8f0681af8f82000c9b0a3ee3
Filter: For = Vincent, Status New or Seen. Show Summary, Type, Due.

## 3. Waiting on you (Belle)
a) Desk log view "Office: for Belle"
https://app.notion.com/p/42b39dee8f0681d5ae7dfabf6377f4e3?v=42b39dee8f0681ce8c96000c26627e2e
Filter: For = Belle, Status New / Seen / With Belle. DISPLAY ONLY. Mara turns each Ask into a normal Needs Belle Work Order with a YOUR MOVE line and pastes its URL into the row's "Work Order" property, so the decision goes through the normal walkthrough (no double asks). Tapping a row opens that Work Order (fallback: Link).
b) Lab rows with Status = Ready for Belle (see 4) count here too.

## 4. Lab decisions (walkthrough, Pursue / Park)
Lab view "Office: ready for Belle"
https://app.notion.com/p/42b39dee8f06814081f0c5bad30fc785?v=42b39dee8f0681acaa11000c98879825
Filter: Status = Ready for Belle. Card: What it is, Who it's for, Why it could matter, Cost, Link; question = "Needs from Belle".
- PURSUE: Status = Pursue; "Belle's call" = "Belle, <time>: Pursue. <note>"; create Work Order for Manager, Requested by Belle, Request "Approved idea: Lab: <Experiment>", Output = Lab row URL, Gate Internal; start "Mara on call". Mara makes Vincent's next-step Marketing Tasks row and a Desk log row For Vincent.
- PARK: Status = Parked; "Belle's call" = "Belle, <time>: Park. <note>". No agent run; Mara tells Vincent on her next shift.
- COMMENT: "Belle's call" = "Belle, <time>: <note>", keep Status; create Work Order for Manager "Note from Belle: about Lab: <Experiment>", Output = Lab row URL; start Mara on call.

## Schemas
Desk log: collection://42b39dee-8f06-8153-93a5-000b8e2175d7
Summary (title), Type (Update/Ask/Answer/FYI/File), From (Belle/Mara/Ivy/Other agent/Vincent/Vincent's agent), For (Belle/Vincent/Mara/Everyone), Status (New/Seen/With Belle/Done/Dropped), Task (relation Marketing Tasks), Lab item (relation Lab), Details, Link (url), Work Order (url), Answer, Due (date), Created, Updated.
Extra view for Mara: "Office: for Mara" ?v=42b39dee8f0681aabc94000ceafd671b (Status New, From Vincent or Vincent's agent).

Lab: collection://42b39dee-8f06-81d2-9353-000bedca18c3
Experiment (title), Status (Idea/Building/Testing/Ready for Belle/Pursue/Parked/Dropped), What it is, Who it's for, Why it could matter, Needs from Belle, Cost, Link (url), Next step, Belle's call, Owner (Vincent/Belle/Mara), Created, Updated.

## Repo
The Vincent desk thread does NOT edit office-v2 or its parts. It branches from claude/project-thread-qc7g0m and only ADDS a section "Shared desk with Vincent (Dec 3)" to manager.md, inbox.md, office-rules.md and a CLAUDE.md line.
