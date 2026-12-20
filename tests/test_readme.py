import re
import unittest
from pathlib import Path

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")


def section(title):
    m = re.search(
        r"^#{1,3}\s+" + re.escape(title) + r"\s*$(.*?)(?=^#{1,3}\s|\Z)",
        README,
        re.S | re.M | re.I,
    )
    return m.group(1) if m else None


class ReadmeTest(unittest.TestCase):
    def test_sections_exist_and_are_nonempty(self):
        for title in ("What it is", "Layout", "Deployment", "Local preview"):
            body = section(title)
            self.assertIsNotNone(body, f"missing section: {title}")
            self.assertGreater(len(body.strip()), 40, f"section too short: {title}")

    def test_layout_mentions_files(self):
        body = section("Layout") or ""
        self.assertIn("index.html", body)
        self.assertIn("img/", body)

    def test_deployment_states_source_branch(self):
        body = section("Deployment") or ""
        self.assertRegex(body, r"GitHub Pages")
        self.assertRegex(body, r"`master`")

    def test_local_preview_has_command(self):
        body = section("Local preview") or ""
        self.assertRegex(body, r"http\.server")

    def test_mentions_discord_bots(self):
        self.assertRegex(section("What it is") or "", r"Discord")


if __name__ == "__main__":
    unittest.main()
