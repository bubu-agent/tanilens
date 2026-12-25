# TaniLens — AI Crop-Health Agent for Indonesian Smallholders

**Nebius AI Builder Hackathon** · Built on Nebius Token Factory · Apache 2.0

A farmer photographs a sick leaf. TaniLens identifies the disease and writes a
**7-day treatment plan the farmer can actually afford** — organic-first, with a
cost estimate in Indonesian rupiah and a clear warning about when to call the
local agricultural extension officer (PPL).

## Why this matters

Indonesia has tens of millions of smallholder farmers. A rice-blast or late-blight
outbreak can wipe out a season's income in a week, and the nearest agronomist is
often hours away. A phone camera plus a vision-language model is the fastest
diagnostic tool most farmers will ever hold — if the answer is practical, cheap,
and in plain language. That is what TaniLens does.

## How it uses Nebius (direct calls, no third-party router)

Every AI call goes **directly** to the Nebius Token Factory OpenAI-compatible API
(`https://api.tokenfactory.nebius.com/v1/`), as required by the hackathon rules §4.

| Step | Model on Token Factory | Job |
|---|---|---|
| 1. See | `nvidia/Nemotron-3.5-Super-VL` | Vision diagnosis: crop, disease/pest, severity, confidence, visible evidence |
| 2. Plan | `moonshotai/Kimi-K2.5` (fallback `nvidia/Nemotron-3_5-Lightning`) | 7-day treatment plan, organic-first, cost in IDR |
| 3. Ground *(optional)* | Tavily Search API | Latest local extension guidance and prices |

Using Nemotron 3.5 Super VL as the core vision model also makes TaniLens eligible
for the **Best Use of NVIDIA** bonus prize; the optional Tavily step makes it
eligible for **Best Use of Tavily**.

## Try it

### Demo mode — no key needed

```bash
pip install -r requirements.txt
uvicorn server:app --port 8000
# open http://localhost:8000
```

Pick one of the three sample cases (rice blast, tomato late blight, chilli
anthracnose). Demo outputs are pre-computed samples and are **clearly labelled
DEMO** in the UI — they are not live model output.

The same page works as a static site (e.g. GitHub Pages): the demo cases are
embedded in `web/index.html`, so judges can try the full flow with no backend.

### Live mode — with a Nebius Token Factory key

```bash
export NEBIUS_API_KEY=...        # free $25 credit via the Nebius Builder Program
export TAVILY_API_KEY=...        # optional, free $25 credit via the same program
uvicorn server:app --port 8000
```

Upload a leaf photo. The backend (`server.py` → `nebius.py`) sends it to
Nemotron 3.5 Super VL, then asks Kimi-K2.5 for the treatment plan.
`/api/health` reports whether the key is configured.

## Project layout

```
tanilens/
├── web/index.html      # single-file web app (demo mode works standalone)
├── server.py           # FastAPI backend: POST /api/diagnose, GET /api/health
├── nebius.py           # agent logic: prompts, Token Factory client, Tavily
├── demo_data.json      # 3 pre-computed demo cases (labelled DEMO)
├── requirements.txt
├── tests/test_demo.py  # stdlib-only smoke tests (no key, no network)
├── registration-prep.md
├── video-script.md     # demo-video narration + storyboard (≤3 min)
└── SUBMISSION.md       # Devpost submission draft text
```

## Tests

```bash
python -m unittest discover -s tests -v
```

No API key and no network needed: the tests check the demo data, the prompt
contract, and that the app only ever calls the Token Factory base URL directly.

## Safety and honesty

- TaniLens gives **decision support, not a professional diagnosis**. The UI and
  every plan say when to see a local extension officer instead.
- The vision model is instructed to report low confidence (or "healthy" /
  "unclear") rather than invent a diagnosis it cannot see evidence for.
- No chemical brand is prescribed; chemical options name only a product *type*,
  with safety notes (gloves, mask, keep away from children and waterways,
  never spray near fish ponds).
- No personal data is collected. Photos are sent to Nebius only for the
  diagnosis the user requested, and are not stored by the server.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
