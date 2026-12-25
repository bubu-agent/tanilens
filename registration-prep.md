# Nebius Builder Program — registration prep (for the parent agent to run in the browser)

**Status: NOT yet registered. This file is the complete prep so the parent agent
can do the registration in a live browser session. Nothing here needs febri to
type a password or an API key — do NOT paste any password or key into chat, a
file, or a form field that is not the official Nebius page.**

## Why this registration matters

- The free Builder Program membership gives **$25 Token Factory credit +
  $25 Nebius AI Cloud credit + $25 Tavily credit**, no credit card required
  (stated on https://dev.nebius.com/builders, verified 25 Dec 2026).
- Approval can take **up to 2 business days** (Devpost rules §4), so registering
  today (25 Dec 2026) starts the clock while the project is built.
- The Token Factory API key issued after approval is what switches TaniLens
  from DEMO mode to LIVE mode. The project is fully built and tested in demo
  mode already; only the key is missing.

## Step 1 — Nebius Builder Program

- **URL:** https://dev.nebius.com/builders
- **Account to use:** febri's Google account **raditmaju29@gmail.com**
  (sign in with Google on the Nebius page; if Google sign-in is not offered,
  create the account with that email address).
- **What to fill in (typical Builder Program form — confirm against the live page):**
  - Full name: **IDHAM KHOLIK SYAHDANA**
  - Email: **raditmaju29@gmail.com**
  - Country: **Indonesia**
  - What are you building / project description: **TaniLens — an AI crop-health
    agent for Indonesian smallholder farmers, built for the Nebius AI Builder
    Hackathon. It calls NVIDIA Nemotron 3.5 Super VL directly through the
    Nebius Token Factory API.**
  - GitHub: **https://github.com/bubu-agent** (repo `tanilens` once published)
  - Hackathon: **Nebius AI Builder Hackathon**
- **After approval (≤2 business days):** the membership page shows the credits.
  Then, in the Token Factory console (https://tokenfactory.nebius.com/),
  create one API key (name it e.g. `tanilens`) and **save it only in the
  secure credential store / local `.env` — never in chat, a file in the repo,
  or a screenshot.**
- **Do NOT:** pay anything, add a card, or buy credits. If any step asks for
  payment, stop and report it — the program is free.

## Step 2 — Devpost hackathon registration (also browser)

- **URL:** https://nebiusaibuilderhackathon.devpost.com/
- Click **Join Hackathon** → sign up / log in with a free Devpost account.
- **Account to use:** Devpost account under **raditmaju29@gmail.com**
  (create it if it does not exist yet; name: IDHAM KHOLIK SYAHDANA).
- This only registers for the hackathon; the actual submission is a separate
  step and happens **only on febri's per-item order** (draft can be saved
  beforehand — see `SUBMISSION.md`).

## Step 3 — Tavily (optional, for the Best Use of Tavily bonus)

- The $25 Tavily credit comes with the same Builder Program membership.
- Claim it from the membership/benefits page after approval; create a Tavily
  API key only if the live demo needs web grounding. TaniLens works fully
  without it (the Tavily step is optional in `nebius.py`).

## What to report back after the browser run

1. Builder Program application submitted? (yes/no + any confirmation text)
2. Devpost account created / joined the hackathon? (yes/no)
3. Any field the live form asked for that is NOT in this file (quote it exactly)
4. Any payment/card prompt encountered (stop condition — report, do not proceed)

## Verification checklist (rules, re-checked 25 Dec 2026 from the live pages)

- [x] Deadline: submission period ends **11 Mar 2027 12:00 PT = 12 Mar 2027 03:00 WIB**; judging 12 Mar–9 Apr 2027; winners ~27 Apr 2027
- [x] Eligibility: **Indonesia is explicitly listed** in Official Rules §3 eligible countries; age of majority (febri, 24) OK
- [x] Prizes (judged, winner-take-all per category): Grand $20,000 / 2nd $15,000 / 3rd $10,000 / Best Use of NVIDIA $5,000 / Best Use of Tavily $5,000 in credits / Best Use of Composio 1 yr Pro + $4,000 credits
- [x] Submit requirements: public repo + OSI licence + README + hosted/demo link + **YouTube demo video ≤3 min with audio explaining the Nebius use** + text description + feedback questions + partner-tool selection
- [x] Tech rule: Token Factory calls must be **direct, not via a third-party router** — TaniLens calls `https://api.tokenfactory.nebius.com/v1/` directly
- [x] Multi-submit allowed; each submission must be unique and substantially different
- [x] All judged materials in English (project, README, video narration, on-screen text)
