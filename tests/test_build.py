import json
import re
import subprocess
import sys
import tempfile
import unittest
from html import unescape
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
                self.assertIn("healthcare, life sciences, and governed AI", html)
                self.assertIn("Chief Architect and CTO", html)
                cases = [html.index(f'href="{base_path}projects/{id}/"') for id in ("clinical-intelligence", "agentic-systems", "tilda", "ibm-commerce")]
                self.assertEqual(cases, sorted(cases))
                topics = [html.index(f'href="{base_path}topics/{id}/"') for id in ("clinical-ai", "agentic-ai", "data-architecture")]
                self.assertEqual(topics, sorted(topics))
                self.assertIn("CAPSICOHEALTH / HEALTHCARE &amp; LIFE SCIENCES", html)
                self.assertIn("CAPSENSA / AI GOVERNANCE &amp; COMPLIANCE", html)
                self.assertIn("compliance-focused automation", html)
                for ring, labels in (("orbit-one", ("HEALTHCARE", "PHARMA", "E-COMMERCE", "FINANCE")), ("orbit-two", ("SYSTEMS", "INTELLIGENCE", "DATA"))):
                    ring_html = re.search(rf'<div class="orbit {ring}">(.*?)</div>', html, re.DOTALL)
                    self.assertIsNotNone(ring_html, ring)
                    for label in labels:
                        self.assertIn(f'>{label}</span>', ring_html.group(1))
                projects = (output / "projects" / "index.html").read_text(encoding="utf-8")
                self.assertLess(projects.index(f'href="{base_path}projects/tilda/"'), projects.index(f'href="{base_path}projects/clinical-intelligence/"'))
                self.assertNotIn('<script src=', html)
                self.assertFalse(list(output.rglob("*.pdf")))
                self.assertFalse(list(output.rglob("*.js")))
                self.assertFalse((output / "technical_portfolio_project.md").exists())
                self.assertFalse(any("Resume" in p.name for p in output.rglob("*")))
                records = json.loads((output / "assets.json").read_text(encoding="utf-8"))
                patent = next(item for item in records if item["id"] == "pat-01")
                self.assertEqual(patent["status"], "in-progress")
                patent_page = (output / "patents" / "index.html").read_text(encoding="utf-8")
                patents = [item for item in records if item["type"] == "patent"]
                for group, title in (("ecommerce", "eCommerce"), ("workflows", "Workflows &amp; BPM"), ("search", "Search"), ("web", "Web")):
                    match = re.search(rf'<section class="patent-group" id="patents-{group}">(.*?)</section>', patent_page, re.DOTALL)
                    self.assertIsNotNone(match, group)
                    section = match.group(1)
                    self.assertIn(title, section)
                    actual = set(re.findall(rf'id="patents-{group}-(pat-\d+)"', section))
                    expected = {item["id"] for item in patents if group in item["patentGroups"]}
                    self.assertTrue(expected, group)
                    self.assertEqual(actual, expected, group)
                    self.assertIn('class="patent-related"', section)
                    for item in (item for item in patents if item["id"] in expected):
                        self.assertIn(item["summary"], unescape(section))
                        self.assertIn(f'href="{item["url"]}" target="_blank" rel="noopener noreferrer"', section)
                        for url in item.get("additionalUrls", []):
                            self.assertIn(f'href="{url}" target="_blank" rel="noopener noreferrer"', section)
                self.assertIn("Some records appear in more than one group", patent_page)
                self.assertIn("Patent source links open in a new tab", patent_page)
                self.assertIn("clinical trials", (output / "projects" / "clinical-intelligence" / "index.html").read_text(encoding="utf-8"))
                sitemap = ET.parse(output / "sitemap.xml")
                locations = [entry.text for entry in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
                self.assertIn("https://example.com" + base_path, locations)
                self.assertEqual(len(locations), len(set(locations)))
                for item in patents:
                    redirect = (output / "evidence" / item["id"] / "index.html").read_text(encoding="utf-8")
                    target = f'{base_path}patents/#patents-{item["patentGroups"][0]}-{item["id"]}'
                    self.assertIn(f'content="0; url={target}"', redirect)
                    self.assertIn(f'href="{target}"', redirect)
                    self.assertNotIn(f'https://example.com{base_path}evidence/{item["id"]}/', locations)
                ET.parse(output / "feed.xml")
                for page in output.rglob("*.html"):
                    if page.parent.parent.name == "evidence" and page.parent.name in {item["id"] for item in patents}:
                        continue
                    metadata = Metadata()
                    metadata.feed(page.read_text(encoding="utf-8"))
                    self.assertEqual(len(metadata.json_ld), 1, str(page))
                    self.assertTrue(all(metadata.descriptions), str(page))
                    self.assertNotRegex(page.read_text(encoding="utf-8"), rf'href="{re.escape(base_path)}evidence/pat-\d+/"')


if __name__ == "__main__":
    unittest.main()