"""TaniLens — core agent logic.

Every AI call goes DIRECTLY to the Nebius Token Factory OpenAI-compatible
API (https://api.tokenfactory.nebius.com/v1/) — never through a third-party
router or provider, as required by the Nebius AI Builder Hackathon rules §4.

Models (all served by Token Factory):
  * Vision + diagnosis:  nvidia/Nemotron-3.5-Super-VL
    (also the model named in the "Best Use of NVIDIA" bonus prize)
  * Treatment planning:  moonshotai/Kimi-K2.5
    (fallback: nvidia/Nemotron-3_5-Lightning)
  * Optional grounding: Tavily Search API (TAVILY_API_KEY) for the latest
    local treatment guidance — the "Best Use of Tavily" bonus prize.
    Tavily is optional; the agent works fully without it.

No API key is ever hard-coded. Keys come only from environment variables.
Without NEBIUS_API_KEY the app runs in DEMO mode with three pre-computed
sample cases, clearly labelled as demo output, so judges can try the full
flow with no key at all.
"""

from __future__ import annotations

import base64
import json
import os
from dataclasses import dataclass

NEBIUS_BASE_URL = "https://api.tokenfactory.nebius.com/v1/"
VISION_MODEL = "nvidia/Nemotron-3.5-Super-VL"
PLANNER_MODEL = "moonshotai/Kimi-K2.5"
PLANNER_FALLBACK_MODEL = "nvidia/Nemotron-3_5-Lightning"

DIAGNOSIS_SYSTEM_PROMPT = """You are TaniLens, an agronomy assistant for Indonesian smallholder farmers.
You look at a photo of a crop leaf or plant and identify the most likely
disease, pest, or nutrient deficiency. Answer ONLY as JSON with these keys:
{
  "crop": "crop name in English",
  "diagnosis": "most likely disease/pest/deficiency in English",
  "diagnosis_id": "short slug, e.g. rice-blast",
  "confidence": 0.0-1.0,
  "severity": "low | moderate | severe",
  "visible_evidence": ["short observed symptom 1", "short observed symptom 2"],
  "alternatives": ["one other possibility", "another possibility"],
  "urgency": "one sentence: how fast the farmer should act"
}
Be honest about uncertainty: if the photo is unclear or the plant looks
healthy, say so (diagnosis "healthy" or "unclear", low confidence).
Never invent a diagnosis you cannot see evidence for."""

PLANNER_SYSTEM_PROMPT = """You are TaniLens, an agronomy assistant for Indonesian smallholder farmers.
Given a crop diagnosis, write a practical 7-day treatment plan a smallholder
farmer can actually follow. Answer ONLY as JSON with these keys:
{
  "immediate_steps": ["step 1 (today)", "step 2", "step 3"],
  "treatment_7day": [{"day": "Day 1-2", "action": "..."}, {"day": "Day 3-4", "action": "..."}, {"day": "Day 5-7", "action": "..."}],
  "organic_first": "cheapest organic / cultural control option, in one sentence",
  "chemical_option": "one labelled product type ONLY if needed, with a safety note (gloves, mask, keep away from children and waterways)",
  "estimated_cost_idr": "rough cost range in Indonesian rupiah, e.g. Rp20.000-Rp50.000",
  "prevention": "two sentences on preventing recurrence",
  "warning": "one sentence: when to see a local agricultural extension officer (PPL) instead"
}
Prefer cheap, locally available options. Write the plan in clear, simple
English. Do not prescribe a specific brand. If the plant is healthy, the plan
is monitoring and prevention only."""


@dataclass
class DiagnosisResult:
    crop: str
    diagnosis: str
    diagnosis_id: str
    confidence: float
    severity: str
    visible_evidence: list
    alternatives: list
    urgency: str
    plan: dict | None = None
    grounded_sources: list | None = None
    mode: str = "live"  # "live" | "demo"
    model: str = VISION_MODEL

    def to_dict(self) -> dict:
        return {
            "crop": self.crop,
            "diagnosis": self.diagnosis,
            "diagnosis_id": self.diagnosis_id,
            "confidence": self.confidence,
            "severity": self.severity,
            "visible_evidence": self.visible_evidence,
            "alternatives": self.alternatives,
            "urgency": self.urgency,
            "plan": self.plan,
            "grounded_sources": self.grounded_sources or [],
            "mode": self.mode,
            "model": self.model,
        }


def get_client():
    """Build the OpenAI-compatible client pointed at Token Factory."""
    from openai import OpenAI

    api_key = os.environ.get("NEBIUS_API_KEY")
    if not api_key:
        raise RuntimeError("NEBIUS_API_KEY is not set")
    return OpenAI(base_url=NEBIUS_BASE_URL, api_key=api_key)


def _parse_json(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```", 2)[1]
        if text.lstrip().lower().startswith("json"):
            text = text.lstrip()[4:]
    return json.loads(text)


def diagnose_image(image_bytes: bytes, crop_hint: str = "") -> DiagnosisResult:
    """Step 1 — vision: Nemotron 3.5 Super VL looks at the leaf photo."""
    client = get_client()
    b64 = base64.b64encode(image_bytes).decode()
    user_text = "Diagnose this crop photo."
    if crop_hint:
        user_text += f" The farmer says the crop is: {crop_hint}."
    resp = client.chat.completions.create(
        model=VISION_MODEL,
        messages=[
            {"role": "system", "content": DIAGNOSIS_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": user_text},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
                    },
                ],
            },
        ],
        temperature=0.2,
        max_tokens=800,
    )
    data = _parse_json(resp.choices[0].message.content or "{}")
    return DiagnosisResult(
        crop=data.get("crop", crop_hint or "unknown"),
        diagnosis=data.get("diagnosis", "unclear"),
        diagnosis_id=data.get("diagnosis_id", "unclear"),
        confidence=float(data.get("confidence", 0.0)),
        severity=data.get("severity", "moderate"),
        visible_evidence=data.get("visible_evidence", []),
        alternatives=data.get("alternatives", []),
        urgency=data.get("urgency", ""),
        mode="live",
        model=VISION_MODEL,
    )


def plan_treatment(result: DiagnosisResult) -> dict:
    """Step 2 — planning: Kimi-K2.5 turns the diagnosis into a 7-day plan."""
    client = get_client()
    prompt = (
        f"Crop: {result.crop}\nDiagnosis: {result.diagnosis}\n"
        f"Severity: {result.severity}\n"
        f"Visible evidence: {', '.join(result.visible_evidence)}\n"
        "Write the 7-day treatment plan."
    )
    last_error: Exception | None = None
    for model in (PLANNER_MODEL, PLANNER_FALLBACK_MODEL):
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": PLANNER_SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.3,
                max_tokens=900,
            )
            return _parse_json(resp.choices[0].message.content or "{}")
        except Exception as exc:  # noqa: BLE001 — fall back to the next model
            last_error = exc
    raise RuntimeError(f"planner failed on both models: {last_error}")


def ground_with_tavily(query: str, max_results: int = 3) -> list:
    """Optional step 3 — Tavily web search for the latest local guidance.

    Returns a list of {title, url, snippet}. Empty list when no Tavily key
    is configured; the agent never depends on it.
    """
    import urllib.request

    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return []
    body = json.dumps(
        {"api_key": api_key, "query": query, "max_results": max_results}
    ).encode()
    req = urllib.request.Request(
        "https://api.tavily.com/search",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read())
    return [
        {"title": r.get("title", ""), "url": r.get("url", ""), "snippet": r.get("content", "")[:200]}
        for r in data.get("results", [])
    ]


def run_agent(image_bytes: bytes, crop_hint: str = "", use_tavily: bool = False) -> DiagnosisResult:
    """Full pipeline: vision diagnosis -> treatment plan -> optional grounding."""
    result = diagnose_image(image_bytes, crop_hint)
    try:
        result.plan = plan_treatment(result)
    except Exception:
        result.plan = None
    if use_tavily and result.diagnosis not in ("healthy", "unclear"):
        try:
            result.grounded_sources = ground_with_tavily(
                f"{result.crop} {result.diagnosis} treatment Indonesia 2026"
            )
        except Exception:
            result.grounded_sources = []
    return result


def load_demo_cases(path: str | None = None) -> list:
    """Pre-computed sample diagnoses for DEMO mode (no API key needed)."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(path or os.path.join(here, "demo_data.json"), encoding="utf-8") as fh:
        return json.load(fh)["cases"]
