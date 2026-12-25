# TaniLens — demo video script (English narration, ≤ 3 minutes)

Target length: **2 minutes 30 seconds**. All on-screen text in English.
Voice: TTS narration (no face on camera required). Music: none — narration only.
File to produce: `video/demo-video.mp4` (see storyboard below).

## Narration (read exactly; ~340 words ≈ 2:25 at a natural pace)

**[0:00–0:15] The problem**
> "In Indonesia, tens of millions of smallholder farmers grow the food the
> country eats. When a disease hits a rice field, a farmer can lose a whole
> season's income in a week — and the nearest plant expert is often hours away.
> TaniLens puts that expert in the farmer's pocket."

**[0:15–0:45] What it is**
> "TaniLens is an AI crop-health agent. You photograph a sick leaf, and it
> tells you what is wrong — and what to do about it, in a plan a small farmer
> can actually afford."

**[0:45–1:30] Live demo — rice blast sample case**
> "Here is a rice leaf with blast disease. I tap the sample case, and TaniLens
> answers in seconds: rice blast, eighty-seven percent confidence, moderate
> severity — and it shows its evidence: spindle-shaped grey lesions with dark
> brown borders. Then the treatment plan: remove infected leaves today, spray
> neem extract on days one and two, check new leaves on days three and four —
> organic first, and a chemical option only if the disease keeps spreading.
> The whole plan costs about twenty to sixty thousand rupiah per hundred
> square metres. And it always says when to call the local extension officer
> instead of guessing."

**[1:30–2:00] How it works on Nebius**
> "Under the hood, everything runs on Nebius Token Factory. The photo goes
> directly to NVIDIA Nemotron 3.5 Super VL — a vision-language model — through
> the Token Factory API. No third-party router. Then Kimi K2.5, on the same
> Token Factory API, writes the seven-day plan. An optional Tavily search adds
> the latest local farming guidance."

**[2:00–2:25] Close**
> "TaniLens works with no key in demo mode, and live with a free Nebius
> Builder Program key. Built for the Nebius AI Builder Hackathon — a small tool
> for the farmers who feed a country. Thank you."

## Storyboard (what is on screen)

| Time | Visual | Audio |
|---|---|---|
| 0:00–0:15 | Title card: "TaniLens — AI Crop-Health Agent" + rice-field image | Problem narration |
| 0:15–0:45 | App home screen (header + sample cases) | "What it is" narration |
| 0:45–1:30 | Screen recording: click "Rice — Blast disease" → result card (diagnosis, confidence, evidence, 7-day plan) scrolls slowly | Demo narration |
| 1:30–2:00 | Diagram card: Photo → Nemotron 3.5 Super VL (Token Factory) → Kimi-K2.5 (Token Factory) → plan; optional Tavily branch | "How it works" narration |
| 2:00–2:25 | Closing card: repo URL + "Demo mode needs no key" | Close narration |

## Recording notes

- Record the app in a desktop browser at 1280×720, demo mode, rice-blast case.
- If the live Nebius key is available by recording day, re-record the demo
  section with a real uploaded leaf photo in LIVE mode instead — that is the
  stronger video. Keep the same narration.
- Verify before handing to febri: duration ≤ 3:00, narration in English,
  every on-screen word in English, no copyrighted music, no third-party logos
  except Nebius/NVIDIA/Tavily as used by the project.
- Upload: YouTube (Public or Unlisted) on febri's channel — **owner step**,
  needs febri's account in a browser.
