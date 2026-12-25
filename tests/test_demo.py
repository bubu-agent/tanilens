import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import nebius  # noqa: E402


class TestDemoData(unittest.TestCase):
    def test_three_cases_with_complete_plans(self):
        cases = nebius.load_demo_cases()
        self.assertEqual(len(cases), 3)
        for case in cases:
            result = case["result"]
            self.assertEqual(result["mode"], "demo")
            self.assertGreaterEqual(result["confidence"], 0.5)
            self.assertIn(result["severity"], ("low", "moderate", "severe"))
            self.assertTrue(result["visible_evidence"])
            plan = result["plan"]
            self.assertEqual(len(plan["immediate_steps"]), 3)
            self.assertEqual(len(plan["treatment_7day"]), 3)
            self.assertIn("Rp", plan["estimated_cost_idr"])
            self.assertTrue(plan["warning"])  # every plan says when to see a PPL

    def test_prompts_require_json_and_honest_uncertainty(self):
        self.assertIn("ONLY as JSON", nebius.DIAGNOSIS_SYSTEM_PROMPT)
        self.assertIn("healthy", nebius.DIAGNOSIS_SYSTEM_PROMPT)
        self.assertIn("unclear", nebius.DIAGNOSIS_SYSTEM_PROMPT)
        self.assertIn("7-day", nebius.PLANNER_SYSTEM_PROMPT)
        self.assertIn("organic", nebius.PLANNER_SYSTEM_PROMPT.lower())

    def test_token_factory_is_direct_and_models_are_current(self):
        # Direct Token Factory endpoint — never a third-party router.
        self.assertEqual(nebius.NEBIUS_BASE_URL, "https://api.tokenfactory.nebius.com/v1/")
        # Nemotron 3.5 Super VL is the current model (MiniMax-M3 was retired
        # from Token Factory serverless on 21 Dec 2026) and the Best Use of
        # NVIDIA model named in the hackathon rules §8.
        self.assertEqual(nebius.VISION_MODEL, "nvidia/Nemotron-3.5-Super-VL")
        self.assertNotIn("MiniMax", nebius.VISION_MODEL + nebius.PLANNER_MODEL)

    def test_no_key_leaks_into_repo(self):
        # No API key VALUE may ever be committed; keys come from env only.
        # `export NEBIUS_API_KEY=...` placeholders are fine.
        import re

        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for root, dirs, files in os.walk(here):
            dirs[:] = [d for d in dirs if d not in (".venv", ".git", "__pycache__")]
            for name in files:
                if name == "test_demo.py":
                    continue  # this test itself mentions the pattern
                if name.endswith((".py", ".md", ".json", ".html", ".txt")):
                    with open(os.path.join(root, name), encoding="utf-8") as fh:
                        text = fh.read()
                    for match in re.finditer(r"NEBIUS_API_KEY=(\S+)", text):
                        self.assertEqual(match.group(1), "...", f"real-looking key in {name}")
                    self.assertNotIn("TAVILY_API_KEY=", text.replace("TAVILY_API_KEY=...", ""))

    def test_demo_json_is_valid(self):
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(here, "demo_data.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(len(data["cases"]), 3)


if __name__ == "__main__":
    unittest.main()
