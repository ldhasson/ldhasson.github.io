#!/usr/bin/env python3
"""Render the explicitly public portfolio registry into portable static files."""
import argparse
import json
import re
import shutil
import tempfile
from datetime import datetime, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

import markdown
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from jsonschema import Draft202012Validator, FormatChecker
from markupsafe import Markup
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parent
LABELS = {"publication": "Publications", "patent": "Patents", "talk": "Talks & demos", "writing": "Writing", "open-source": "Open source", "reference": "References"}
ROUTES = {"publication": "publications/", "patent": "patents/", "talk": "talks/", "writing": "writing/", "open-source": "open-source/", "reference": "references/"}
PATENT_GROUPS = (("ecommerce", "eCommerce"), ("workflows", "Workflows & BPM"), ("search", "Search"), ("web", "Web"))
CONSOLIDATED_TYPES = frozenset(("publication", "talk", "reference"))
DIRECT_SOURCE_TYPES = CONSOLIDATED_TYPES | {"patent"}
HOME_CASE_LABELS = {"clinical-intelligence": "CAPSICOHEALTH / HEALTHCARE & LIFE SCIENCES", "agentic-systems": "CAPSENSA / AI GOVERNANCE & COMPLIANCE", "tilda": "DATA ARCHITECTURE", "ibm-commerce": "ENTERPRISE SYSTEMS"}
HOME_CASE_SUMMARIES = {"agentic-systems": "Capabilities-first AI, security and compliance-focused automation for regulated environments."}
HOME_CASE_PRIORITY = ("clinical-intelligence", "agentic-systems")
HOME_TOPIC_PRIORITY = ("clinical-ai", "agentic-ai")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.canonicals = []
        self.anchors = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in ("a", "link") and "href" in values:
            self.urls.append(values["href"])
        if tag == "a" and "href" in values:
            self.anchors.append(values)
        if tag == "link" and values.get("rel") == "canonical":
            self.canonicals.append(values.get("href"))
        if tag == "img" and "src" in values:
            self.urls.append(values["src"])


def is_external(url, base):
    target, origin = urlparse(url), urlparse(base)
    if not target.netloc or target.scheme not in ("", "http", "https"):
        return False
    return (target.scheme or origin.scheme, target.netloc.lower()) != (origin.scheme, origin.netloc.lower())


def render_markdown(source, base):
    class ExternalLinks(Treeprocessor):
        def run(self, root):
            for element in root.iter("a"):
                if is_external(element.get("href", ""), base):
                    element.set("target", "_blank")
                    element.set("rel", "noopener noreferrer")
                    label = element.get("aria-label") or "".join(element.itertext())
                    element.set("aria-label", f"{label} (opens in a new tab)")
            return root

    renderer = markdown.Markdown()
    renderer.treeprocessors.register(ExternalLinks(renderer), "external-links", 5)
    return Markup(renderer.convert(escape(source)))


def load_data():
    data = json.loads((ROOT / "data" / "portfolio.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "schemas" / "portfolio.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(data)
    for collection in ("topics", "caseStudies", "assets"):
        ids = [item["id"] for item in data[collection]]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate ID in {collection}")
    topics = {item["id"] for item in data["topics"]}
    assets = {item["id"] for item in data["assets"]}
    for item in data["caseStudies"] + data["assets"]:
        if set(item["topics"]) - topics:
            raise ValueError(f"Unknown topic in {item['id']}")
        if set(item.get("related", [])) - assets:
            raise ValueError(f"Unknown related asset in {item['id']}")
        if item in data["assets"] and not item.get("url") and item.get("status") != "in-progress":
            raise ValueError(f"Source or in-progress status required: {item['id']}")
    for item in data["assets"]:
        for field in ("year", "status", "summary", "url"):
            item.setdefault(field, "")
        if item["type"] == "patent":
            item["status"] = "in-progress"
    return data


def prioritize(items, ids):
    by_id = {item["id"]: item for item in items}
    missing = set(ids) - by_id.keys()
    if missing:
        raise ValueError(f"Missing homepage priorities: {', '.join(sorted(missing))}")
    return [by_id[id] for id in ids] + [item for item in items if item["id"] not in ids]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="https://ldhasson.github.io", help="Public origin, without a path")
    parser.add_argument("--base-path", default="/", help="Deployment path, e.g. /portfolio/")
    parser.add_argument("--output", type=Path, default=ROOT / "public", help="Generated output directory")
    args = parser.parse_args()
    origin = urlparse(args.base_url)
    if origin.scheme not in ("https", "http") or not origin.netloc or origin.path not in ("", "/") or origin.query or origin.fragment:
        parser.error("--base-url must be an HTTP(S) origin without path, query, or fragment")
    if not re.fullmatch(r"/(?:[A-Za-z0-9._~-]+/)*", args.base_path) or ".." in args.base_path.split("/"):
        parser.error("--base-path must start and end with / and contain only URL-safe path segments")
    base = args.base_url.rstrip("/")
    output = args.output.resolve()
    if output == ROOT or output in ROOT.parents:
        parser.error("Output cannot be the repository root or one of its parents")
    data = load_data()
    profile = data["profile"]
    topics = {topic["id"]: topic for topic in data["topics"]}
    assets = {asset["id"]: asset for asset in data["assets"]}
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html", "xml"]), undefined=StrictUndefined)
    env.filters["source_host"] = lambda url: urlparse(url).hostname or "source"
    template = env.get_template("page.html")
    redirect_template = env.get_template("redirect.html")
    link = lambda path: args.base_path + path.lstrip("/")
    pages = {}
    redirects = {}

    def page(route, title, description, kind, **context):
        if route in pages:
            raise ValueError(f"Duplicate route: {route}")
        canonical = base + link(route)
        person_id = base + link("about/") + "#laurent-hasson"
        structured = {"@context": "https://schema.org", "@graph": [
            {"@type": "Person", "@id": person_id, "name": profile["name"], "url": base + link("about/"), "sameAs": [profile["linkedin"]]},
            {"@type": "WebSite", "@id": base + link("") + "#website", "url": base + link(""), "name": "Laurent Hasson — Technical Portfolio", "author": {"@id": person_id}},
            {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical, "name": title, "description": description, "isPartOf": {"@id": base + link("") + "#website"}}
        ]}
        pages[route] = template.render(title=title, description=description, canonical=canonical, structured=structured, profile=profile, link=link, labels=LABELS, category_routes=ROUTES, kind=kind, direct_source_types=DIRECT_SOURCE_TYPES, consolidated_types=CONSOLIDATED_TYPES, **context)

    page("", profile["name"], profile["description"], "home", cases=prioritize(data["caseStudies"], HOME_CASE_PRIORITY), topics=prioritize(data["topics"], HOME_TOPIC_PRIORITY), home_case_labels=HOME_CASE_LABELS, home_case_summaries=HOME_CASE_SUMMARIES)
    page("about/", "About", "The career and approach of engineer and architect Laurent Hasson.", "about")
    page("contact/", "Contact", "Connect with Laurent Hasson about engineering, architecture and collaboration.", "contact")
    page("projects/", "Selected work", "Architectural case studies in data, AI, healthcare and commerce.", "projects", cases=data["caseStudies"])
    for case in data["caseStudies"]:
        # Escape source Markdown before conversion: raw HTML is not an allowed authoring feature.
        body = render_markdown(case["body"], base)
        page(f"projects/{case['id']}/", case["title"], case["summary"], "case", item=case, body=body, related=[assets[id] for id in case["related"]])
    page("topics/", "Expertise", "Explore connected technical topics across the portfolio.", "topics", topics=data["topics"])
    for topic in data["topics"]:
        page(f"topics/{topic['id']}/", topic["title"], topic["description"], "topic", item=topic, cases=[case for case in data["caseStudies"] if topic["id"] in case["topics"]], items=[item for item in data["assets"] if topic["id"] in item["topics"]])
    page("evidence/", "The library", "A source-linked catalog of research, writing, patents, talks and software.", "library", heading="All records", items=data["assets"], catalog_type=None)
    for kind, label in LABELS.items():
        items = [item for item in data["assets"] if item["type"] == kind]
        item_ids = {item["id"] for item in items}
        item_topics = {topic for item in items for topic in item["topics"]}
        category_topics = [topic for topic in data["topics"] if topic["id"] in item_topics]
        category_cases = [case for case in data["caseStudies"] if item_ids.intersection(case["related"])]
        patent_groups = []
        if kind == "patent":
            for group_id, title in PATENT_GROUPS:
                group_items = [item for item in items if group_id in item["patentGroups"]]
                group_ids = {item["id"] for item in group_items}
                group_topics = {topic for item in group_items for topic in item["topics"]}
                patent_groups.append({"id": group_id, "title": title, "items": group_items,
                                      "topics": [topic for topic in data["topics"] if topic["id"] in group_topics],
                                      "cases": [case for case in data["caseStudies"] if group_ids.intersection(case["related"])]})
        page(ROUTES[kind], label, f"Explore {label.lower()} in Laurent Hasson's technical portfolio.", "library", heading=label, items=items, patent_groups=patent_groups, catalog_type=kind, category_topics=category_topics, category_cases=category_cases)
    for item in data["assets"]:
        route = f"evidence/{item['id']}/"
        if item["type"] == "patent":
            target = link(f"patents/#patents-{item['patentGroups'][0]}-{item['id']}")
            redirects[route] = redirect_template.render(target=target, canonical=base + link("patents/"), label="the patent listing")
        elif item["type"] in CONSOLIDATED_TYPES:
            category = ROUTES[item["type"]]
            target = link(f"{category}#record-{item['id']}")
            redirects[route] = redirect_template.render(target=target, canonical=base + link(category), label=LABELS[item["type"]].lower())
        else:
            page(route, item["title"], item.get("summary") or f"{LABELS[item['type']]} in Laurent Hasson's technical portfolio.", "asset", item=item, item_topics=[topics[id] for id in item["topics"]], related_cases=[case for case in data["caseStudies"] if item["id"] in case["related"]])

    if pages.keys() & redirects.keys():
        raise ValueError("A redirect conflicts with a public page")

    with tempfile.TemporaryDirectory(prefix="portfolio-build-") as temp:
        staging = Path(temp)
        for route, content in (pages | redirects).items():
            destination = staging / route / "index.html"
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
        (staging / "assets").mkdir()
        shutil.copyfile(ROOT / "static" / "style.css", staging / "assets" / "style.css")
        (staging / "assets.json").write_text(json.dumps(data["assets"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (staging / ".nojekyll").touch()
        (staging / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}{link('sitemap.xml')}\n", encoding="utf-8")
        sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for route in pages:
            ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = base + link(route)
        ET.ElementTree(sitemap).write(staging / "sitemap.xml", encoding="utf-8", xml_declaration=True)
        now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        atom = "http://www.w3.org/2005/Atom"
        ET.register_namespace("", atom)
        feed = ET.Element(f"{{{atom}}}feed")
        for tag, text in (("title", "Laurent Hasson — Portfolio"), ("id", base + link("feed.xml")), ("updated", now)):
            ET.SubElement(feed, f"{{{atom}}}{tag}").text = text
        ET.SubElement(feed, f"{{{atom}}}link", href=base + link("feed.xml"), rel="self")
        ET.SubElement(feed, f"{{{atom}}}link", href=base + link(""), rel="alternate")
        for item in data["assets"]:
            if item["type"] not in ("publication", "writing") or item.get("status") == "in-progress" or not item.get("year"):
                continue
            entry = ET.SubElement(feed, f"{{{atom}}}entry")
            entry_id = base + link(f"evidence/{item['id']}/")
            url = base + link(f"{ROUTES[item['type']]}#record-{item['id']}") if item["type"] in CONSOLIDATED_TYPES else entry_id
            for tag, text in (("title", item["title"]), ("id", entry_id), ("updated", now), ("summary", item.get("summary") or item["title"])):
                ET.SubElement(entry, f"{{{atom}}}{tag}").text = text
            ET.SubElement(entry, f"{{{atom}}}link", href=url)
        ET.ElementTree(feed).write(staging / "feed.xml", encoding="utf-8", xml_declaration=True)

        canonical_seen = set()
        for route in pages:
            parsed = Links()
            parsed.feed((staging / route / "index.html").read_text(encoding="utf-8"))
            if len(parsed.canonicals) != 1 or parsed.canonicals[0] in canonical_seen:
                raise ValueError(f"Missing or duplicate canonical on {route}")
            canonical_seen.add(parsed.canonicals[0])
            for anchor in parsed.anchors:
                if is_external(anchor["href"], base) and (anchor.get("target") != "_blank" or not {"noopener", "noreferrer"}.issubset(anchor.get("rel", "").split())):
                    raise ValueError(f"External link must open safely in a new tab on {route}: {anchor['href']}")
            for url in parsed.urls:
                if not url.startswith(args.base_path) or url.startswith("//"):
                    continue
                path = urlparse(url).path[len(args.base_path):]
                target = staging / path
                if not path or path.endswith("/"):
                    target /= "index.html"
                if not target.is_file():
                    raise ValueError(f"Broken internal link on {route}: {url}")

        # Only delete stale files previously produced by this builder; preserve unrelated files.
        manifest_path = output / ".portfolio-manifest.json"
        old = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
        generated = sorted(p.relative_to(staging).as_posix() for p in staging.rglob("*") if p.is_file())
        output.mkdir(parents=True, exist_ok=True)
        for name in old:
            candidate = (output / name).resolve()
            if name not in generated and candidate.is_relative_to(output) and candidate.is_file():
                candidate.unlink()
        for name in generated:
            target = output / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(staging / name, target)
        manifest_path.write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(pages)} pages and {len(redirects)} redirects; validated internal links in {output}")


if __name__ == "__main__":
    main()