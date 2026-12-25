# Devpost submission draft — TaniLens (DO NOT SUBMIT without febri's per-item order)

Hackathon: Nebius AI Builder Hackathon
Devpost: https://nebiusaibuilderhackathon.devpost.com/
Deadline: 11 Mar 2027 12:00 PT (12 Mar 2027 03:00 WIB) — submit well before this.
Prize model: judged, winner-take-all per category. Grand $20,000 / 2nd $15,000 /
3rd $10,000 / Best Use of NVIDIA $5,000 / Best Use of Tavily $5,000 credits.

## Title

**TaniLens — AI Crop-Health Agent for Indonesian Smallholders**

## Tagline

Photograph a sick leaf, get a diagnosis and a 7-day treatment plan a farmer
can actually afford — powered by NVIDIA Nemotron on Nebius Token Factory.

## Description (Devpost "What it does" — paste as-is)

Indonesia has tens of millions of smallholder farmers. A rice-blast or
late-blight outbreak can wipe out a season's income in a week, and the nearest
agronomist is often hours away. TaniLens puts a plant doctor in the farmer's
pocket: photograph a sick leaf and the agent identifies the disease and writes
a 7-day treatment plan that is organic-first, priced in Indonesian rupiah, and
honest about when to call the local agricultural extension officer instead.

How it works:
1. **See** — the photo goes directly to NVIDIA Nemotron 3.5 Super VL through
   the Nebius Token Factory API (OpenAI-compatible endpoint, direct call, no
   third-party router). The model returns the crop, the most likely disease or
   pest, severity, confidence, and the visible evidence behind the call — and
   it is instructed to say "healthy" or "unclear" rather than invent a
   diagnosis it cannot see.
2. **Plan** — Kimi-K2.5 on the same Token Factory API turns the diagnosis into
   a practical 7-day plan: what to do today, what to spray or remove on days
   1–2, 3–4 and 5–7, the cheapest organic option first, one chemical option
   only if needed (product type, never a brand, with safety notes), a cost
   estimate in rupiah, and prevention for next season.
3. **Ground (optional)** — Tavily search adds the latest local extension
   guidance, so advice is not frozen at the model's training date.

The app works with no API key in demo mode (three pre-computed sample cases —
rice blast, tomato late blight, chilli anthracnose — clearly labelled DEMO), so
judges can try the full flow immediately. With a Nebius Token Factory key it
runs live end to end.

Built with: Python + FastAPI backend, a single-file web app, and the Nebius
Token Factory API. No other inference provider is used.

## Links (fill in once published)

- Public repo: https://github.com/bubu-agent/tanilens — PUBLIC, Apache 2.0 detected by GitHub, README verified loading from raw.githubusercontent.com (25 Dec 2026)
- Demo / hosted app: static demo works from `web/index.html` (GitHub Pages: enable Pages on the repo, or serve locally per README). Live backend needs the Token Factory key (see registration-prep.md).
- Demo video (YouTube, ≤3 min): _TO BE UPLOADED after febri approves the video_ — draft v0 already rendered locally at `video/demo-video.mp4` (2:02, 1280×720, English TTS narration, real app screenshots, frames verified). Upload is Unlisted or Public on febri's channel — owner step in a browser.

## Partner tools used (select on the form)

- NVIDIA — Nemotron 3.5 Super VL is the core vision model (Best Use of NVIDIA)
- Tavily — optional grounding search (Best Use of Tavily)

## Feedback questions

Answer on the form at submit time: Token Factory was straightforward to use
(OpenAI-compatible client, two-line change); the model catalogue and the
December deprecation notice mattered — the project uses Nemotron 3.5 Super VL,
the documented replacement for the retired MiniMax-M3.

## Pre-submit checklist (all must be true before asking febri for the order)

- [x] Repo public, Apache 2.0 LICENSE at root, README with setup instructions
- [x] App runs: demo mode verified (server health + demo-cases + index 200),
      tests 5/5 pass (`python -m unittest discover -s tests`)
- [x] All judged text in English (title, description, README, video narration)
- [ ] Builder Program approved + Token Factory key issued (registration-prep.md)
- [ ] Live end-to-end test with a real leaf photo through the Token Factory key
- [ ] Demo video recorded (real screen recording), ≤3 min, febri has seen it
- [ ] Hosted demo link loads from a fresh view
- [ ] Febri's explicit per-item submit order in his own words
