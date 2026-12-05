# Nova Live: the call app, and Mia

Belle's order, Dec 5, 2026 (Manila): an app like Granola, but ours. It transcribes every call, answers the client's questions while she talks, and after the call cleans the transcript up, turns it into a meeting note and files it, so it becomes the source of truth for that client. A new agent, Mia, works behind it.

- App: **Nova Live**, https://claude.ai/artifact/5DMVjtRoM6S2PoWXo8xghG (private to Belle). Source: `docs/nova-live.html`.
- Agent: **Mia**, Client social and Meta ads specialist, works under Nova. File `.claude/agents/client-ads.md`. Work Orders, Roster and Run Log name: "Client ads". On-call task: "Viable AI Office: Mia on call (Client ads)" (`trig_01DFkRmF1AtTecwv4bo9AkXu`).
- Belle is the face on every call. Mia never contacts a client.

## What you need

| Need | Why |
|---|---|
| Chrome, or the Claude desktop app (its main window) | Live listening only works there. Other browsers can paste text instead. |
| Signed in to claude.ai | The app asks Claude for answers and for the clean-up. No API key, no extra cost. |
| The Notion connector, connected in claude.ai Settings, Connectors | Reads client files, saves notes. Already connected for the office. |
| Zoom or Google Meet, speakers on | The app hears the client through the laptop mic, so no headphones for now. |
| Allow 4 prompts the first time | Microphone, Claude, Notion, Claude Code Remote (to start Mia). Each is asked once. |

Nothing to install and nothing to buy.

## A call, step by step

1. Open Nova Live and put its window beside Zoom or Meet. Don't leave it in a hidden tab: the browser pauses listening when the page is hidden.
2. Pick the **client** (from Notion) or **+ New client** (type the name, pick the niche). Pick the **call type** and, if you like, your **goal** for the call.
3. Say to the client: "Mind if I run a live transcript so I don't miss anything?"
4. Press **Start listening**. The transcript fills in on the right.
5. When the client asks something, Nova's answer appears on its own on the left: **the big card is what to say now**, with "Ask back" (a follow-up question) and "Careful" (what not to promise). Click any transcript line, or type a question, to get an answer right away.
6. Press **End call and save**. That's it. The app:
   1. **Cleans up the transcript**: fixes misheard words from context, labels Belle and Client, keeps the time stamps, marks anything it can't make out as `[unclear]` and unsure numbers as `[check]`. It never makes anything up.
   2. **Writes the meeting note**: Summary, What they want, Their numbers, Pain points and objections, What Belle said or promised, Decisions, Next steps, Mia's first take, To confirm.
   3. **Saves to Notion** with no approval step: the call note (note + cleaned transcript + transcript as heard), the client file (new or updated: stage, niche, "What we know", next step, last call) and a Work Order for Mia.
   4. **Starts Mia** right away.
7. Optional: **Save a copy to laptop** (a Markdown file in Downloads) or **Copy note**. Then **New call**.

If the app closes mid-call, the transcript is kept in that browser and comes back when you reopen it. If a save step fails, press **Try again**; finished steps are not repeated.

## What each call type changes

| Call type | Live answers focus on | Mia does after |
|---|---|---|
| Sales or discovery | Questions, objections, qualifying questions | Fit check, next questions, first strategy outline. Website or AI work: proposal goes to Rico. |
| Strategy session | Objective, structure, audiences, placements, bid strategy, budget, learning test, creative angles | Strategy draft in the client file, test plan with a kill rule, 4-week content plan if social is in scope |
| Reporting | Explaining results, keep / fix / kill, next test | Client-ready report draft |
| Check-in | What's missing or blocked, next step and owner | Updated next steps |
| Onboarding | Access, Page and Instagram, pixel and lead form, assets, offer, approver | Onboarding list, who owes what |

## Where it lives in Notion (the source of truth)

Under Viable Works HQ, 04 Delivery & Ops:

- **Nova client files** (`collection://42d39dee-8f06-8130-b638-000bad295432`): one row per client or prospect. Niche, Stage (Discovery call, Prospect, Proposal, Onboarding, Active client, Not a fit), Contact, Website, **What we know** (the living profile the app reads before every call), Next step, Last call, links to Leads and Clients, and all its Calls. The page body is the client's folder: Goals, Offer and budget, Audiences, Strategy, Decisions, Reports, Open questions. Mia keeps it up to date.
- **Nova call notes** (`collection://42d39dee-8f06-81e3-add0-000b9c1485f6`): one row per call. Client file, Date, Call type, Summary, Next steps, Stage after call, Minutes, Mia follow-up.
- **Work Orders**: "Call follow-up: <client> (<call type>)", Agent "Client ads".

Group or filter by Niche, Stage or Call type in Notion to see clients from discovery call to onboarding.

## How it stays accurate with garbled audio

- Live answers read the last few minutes, not one sentence, so one misheard word doesn't throw them off.
- The app knows the client's name, niche and services (from the client file) and Meta ad words (pixel, Advantage+, CPL, ROAS and so on).
- After the call, a stronger model re-reads the whole transcript to fix words and work out who spoke.
- Anything it can't make out is `[unclear]`, unsure numbers are `[check]`, and both are listed under "To confirm" in the note. Mia treats them as unconfirmed.
- The "transcript as heard" is kept under the cleaned one, so anything can be checked.

## Limits today

- **Transcript, not audio.** The app keeps text only.
- **One microphone.** With headphones on, it mostly hears only Belle. If Chrome's echo cancelling turns out to filter the client's voice from the mic, or Belle wants headphones, the upgrade is a paid transcription service that captures the call audio and labels speakers. Penny logs the cost; Belle approves.
- **Mia's on-call task carries no connectors.** Like the other on-call tasks it was created without a stored connector list (connector lists can't be set from a session in this organization). If Mia's first run can't reach Notion, add Notion to the task in claude.ai's scheduled tasks settings.
- **Consent.** Always ask before transcribing (Philippines Anti-Wiretapping Act and some US states require everyone's consent).

## Changing it

- The app: edit `docs/nova-live.html`, commit, and republish the artifact (slug `221e1c55-dc5e-421d-95ea-95d9ac763863`). Its look follows the website V10.1 app screens in Figma (page "Free resources (V10.1)": Front Desk Simulator v2 and Demo v1): dark navy with a violet glow, rounded panels, a white pill for the main action. Light mode uses the V10 light sections (lavender page, white cards). It follows the laptop setting; the Theme pill in the top bar switches Auto, Light and Dark.
- Mia: edit `.claude/agents/client-ads.md` and commit; the stored task prompt is the summary that wins if the repo can't be read, so change it too when her job changes.
