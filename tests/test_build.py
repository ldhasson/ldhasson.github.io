import json
import importlib.util
import re
import subprocess
import sys
import tempfile
import unittest
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.capture = False
        self.json_ld = []
        self.descriptions = []
        self.anchors = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "script" and values.get("type") == "application/ld+json":
            self.capture = True
        if tag == "meta" and values.get("name") == "description":
            self.descriptions.append(values.get("content", ""))
        if tag == "a" and "href" in values:
            self.anchors.append(values)

    def handle_endtag(self, tag):
        if tag == "script":
            self.capture = False

    def handle_data(self, data):
        if self.capture:
            self.json_ld.append(json.loads(data))


class BuildTest(unittest.TestCase):
    def test_theme_contrast(self):
        css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
        variables = dict(re.findall(r"--(bg|muted|text|accent|text-accent):(#\w{6})", css))
        self.assertEqual(variables["text-accent"], "#9ee3d6")

        def luminance(color):
            rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
            return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

        for foreground, background in ((variables["text"], variables["bg"]), (variables["muted"], "#1b304d"), (variables["text-accent"], "#203a60"), (variables["text-accent"], "#17283f"), ("#101c30", variables["accent"]), ("#101c30", "#c9dcff"), ("#dce9fc", "#17283f")):
            light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
            self.assertGreaterEqual((light + 0.05) / (dark + 0.05), 4.5, (foreground, background))

    def test_external_markdown_links(self):
        spec = importlib.util.spec_from_file_location("portfolio_build", ROOT / "build.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        rendered = str(builder.render_markdown("[External](https://other.example/a) [Internal](/topics/) [Own](https://example.com/about/) [Protocol](//other.example/b) <script>alert(1)</script>", "https://example.com"))
        parsed = Metadata()
        parsed.feed(rendered)
        links = {item["href"]: item for item in parsed.anchors}
        for href in ("https://other.example/a", "//other.example/b"):
            self.assertEqual(links[href].get("target"), "_blank")
            self.assertTrue({"noopener", "noreferrer"}.issubset(links[href].get("rel", "").split()))
            self.assertIn("opens in a new tab", links[href].get("aria-label", ""))
        for href in ("/topics/", "https://example.com/about/"):
            self.assertNotIn("target", links[href])
        self.assertNotIn("<script>", rendered)

    def test_root_and_subpath(self):
        for base_path in ("/", "/portfolio/"):
            with self.subTest(base_path=base_path), tempfile.TemporaryDirectory() as temp:
                output = Path(temp) / "site"
                subprocess.run([sys.executable, str(ROOT / "build.py"), "--base-url", "https://example.com", "--base-path", base_path, "--output", str(output)], check=True)
                html = (output / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'href="{base_path}projects/"', html)
                self.assertIn("Building what", html)
                self.assertIn('<span class="brand-mark">LDH<span>.</span></span>', html)
                self.assertIn('<div class="art-center"><span>LDH</span>', html)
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
                categories = {"publication": "publications", "talk": "talks", "reference": "references"}
                consolidated = [item for item in records if item["type"] in categories]
                for kind, route in categories.items():
                    catalog = (output / route / "index.html").read_text(encoding="utf-8")
                    self.assertIn('class="patent-related"', catalog)
                    self.assertIn(f'href="{base_path}topics/', catalog)
                    for item in (item for item in consolidated if item["type"] == kind):
                        match = re.search(rf'<article class="asset-row" id="record-{re.escape(item["id"])}">(.*?)</article>', catalog, re.DOTALL)
                        self.assertIsNotNone(match, item["id"])
                        article = unescape(match.group(1))
                        self.assertIn(item["title"], article)
                        if item["summary"]:
                            self.assertIn(item["summary"], article)
                        if item.get("details"):
                            self.assertIn(item["details"], article)
                        if item["status"] == "in-progress":
                            self.assertIn("In progress", article)
                        if item["url"]:
                            self.assertIn(f'href="{item["url"]}" target="_blank" rel="noopener noreferrer"', article)
                        else:
                            self.assertNotIn("<a ", article)
                        for url in item.get("additionalUrls", []):
                            self.assertIn(f'href="{url}" target="_blank" rel="noopener noreferrer"', article)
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
                for item in consolidated:
                    redirect = (output / "evidence" / item["id"] / "index.html").read_text(encoding="utf-8")
                    target = f'{base_path}{categories[item["type"]]}/#record-{item["id"]}'
                    self.assertIn(f'content="0; url={target}"', redirect)
                    self.assertIn(f'href="{target}"', redirect)
                    self.assertNotIn(f'https://example.com{base_path}evidence/{item["id"]}/', locations)
                feed = ET.parse(output / "feed.xml")
                entries = feed.findall("{http://www.w3.org/2005/Atom}entry")
                publication = next(entry for entry in entries if entry.find("{http://www.w3.org/2005/Atom}id").text.endswith("/evidence/pub-01/"))
                self.assertEqual(publication.find("{http://www.w3.org/2005/Atom}link").get("href"), f"https://example.com{base_path}publications/#record-pub-01")
                redirect_ids = {item["id"] for item in patents + consolidated}
                for page in output.rglob("*.html"):
                    if page.parent.parent.name == "evidence" and page.parent.name in redirect_ids:
                        continue
                    metadata = Metadata()
                    metadata.feed(page.read_text(encoding="utf-8"))
                    self.assertEqual(len(metadata.json_ld), 1, str(page))
                    self.assertTrue(all(metadata.descriptions), str(page))
                    for anchor in metadata.anchors:
                        url = urlparse(anchor["href"])
                        if url.netloc and url.netloc.lower() != "example.com":
                            self.assertEqual(anchor.get("target"), "_blank", str(page))
                            self.assertTrue({"noopener", "noreferrer"}.issubset(anchor.get("rel", "").split()), str(page))
                        self.assertNotIn(anchor["href"], {f'{base_path}evidence/{id}/' for id in redirect_ids}, str(page))


if __name__ == "__main__":
    unittest.main()