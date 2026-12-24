import json
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.capture = False
        self.json_ld = []
        self.descriptions = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "script" and values.get("type") == "application/ld+json":
            self.capture = True
        if tag == "meta" and values.get("name") == "description":
            self.descriptions.append(values.get("content", ""))

    def handle_endtag(self, tag):
        if tag == "script":
            self.capture = False

    def handle_data(self, data):
        if self.capture:
            self.json_ld.append(json.loads(data))


class BuildTest(unittest.TestCase):
    def test_root_and_subpath(self):
        for base_path in ("/", "/portfolio/"):
            with self.subTest(base_path=base_path), tempfile.TemporaryDirectory() as temp:
                output = Path(temp) / "site"
                subprocess.run([sys.executable, str(ROOT / "build.py"), "--base-url", "https://example.com", "--base-path", base_path, "--output", str(output)], check=True)
                html = (output / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'href="{base_path}projects/"', html)
                self.assertIn("Building what", html)
                self.assertNotIn('<script src=', html)
                self.assertFalse(list(output.rglob("*.pdf")))
                self.assertFalse(list(output.rglob("*.js")))
                self.assertFalse((output / "technical_portfolio_project.md").exists())
                self.assertFalse(any("Resume" in p.name for p in output.rglob("*")))
                records = json.loads((output / "assets.json").read_text(encoding="utf-8"))
                patent = next(item for item in records if item["id"] == "pat-01")
                self.assertEqual(patent["status"], "in-progress")
                self.assertIn("In progress", (output / "evidence" / "pat-01" / "index.html").read_text(encoding="utf-8"))
                self.assertIn("clinical trials", (output / "projects" / "clinical-intelligence" / "index.html").read_text(encoding="utf-8"))
                sitemap = ET.parse(output / "sitemap.xml")
                locations = [entry.text for entry in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
                self.assertIn("https://example.com" + base_path, locations)
                self.assertEqual(len(locations), len(set(locations)))
                ET.parse(output / "feed.xml")
                for page in output.rglob("*.html"):
                    metadata = Metadata()
                    metadata.feed(page.read_text(encoding="utf-8"))
                    self.assertEqual(len(metadata.json_ld), 1, str(page))
                    self.assertTrue(all(metadata.descriptions), str(page))


if __name__ == "__main__":
    unittest.main()