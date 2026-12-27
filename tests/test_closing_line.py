"""The last line after a research run does not say it worked: a failed call gets the same line.

A stand-in takes the place of OpenAI: no key, no network, no paid call.

    python -m unittest discover -s tests
"""

import asyncio
import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import openai_agents_research  # noqa: E402
import openai_deep_research_api  # noqa: E402
import openai_research_interface  # noqa: E402

LINE = "Finished. If a call failed, its error is shown above."


class FailingClient:
    """In place of openai.OpenAI: every call fails."""

    def __init__(self, *args, **kwargs):
        self.responses = self

    def create(self, **kwargs):
        raise RuntimeError("stand-in: the model does not exist")


class NoOutput:
    """In place of an agent run whose output cannot be read."""

    async def stream_events(self):
        for event in ():
            yield event

    def final_output_as(self, kind):
        raise RuntimeError("stand-in: no output")


def run(module, *args):
    out = io.StringIO()
    with patch.object(sys, "argv", [module.__name__, "-q", "a question", *args]), \
            patch.dict(os.environ, {"OPENAI_API_KEY": "stand-in"}), redirect_stdout(out):
        asyncio.run(module.main())
    return out.getvalue()


class ClosingLine(unittest.TestCase):
    def check(self, out, error):
        self.assertIn(error, out)
        self.assertTrue(out.rstrip().endswith(LINE), out[-200:])
        self.assertNotIn("completed successfully", out)

    def test_deep_research_api(self):
        with patch.object(openai_deep_research_api, "OpenAI", FailingClient):
            self.check(run(openai_deep_research_api), "Deep Research API error: stand-in")

    def test_unified_interface(self):
        with patch.object(openai_deep_research_api, "OpenAI", FailingClient):
            self.check(run(openai_research_interface, "-m", "deep-research"), "Deep Research API error: stand-in")

    def test_agents(self):
        with patch.object(openai_agents_research.Runner, "run_streamed", return_value=NoOutput()):
            self.check(run(openai_agents_research), "could not retrieve final output: stand-in")

    def test_no_program_keeps_the_old_line(self):
        for path in ROOT.rglob("*.py"):
            if not {"tests", ".venv", "venv"} & set(path.relative_to(ROOT).parts):
                with self.subTest(path=str(path.relative_to(ROOT))):
                    self.assertEqual(path.read_text(encoding="utf-8").count("Research completed successfully"), 0)


if __name__ == "__main__":
    unittest.main()
