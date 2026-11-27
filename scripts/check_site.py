"""Check generated bilingual HTML and downloads without a browser or network."""
from html.parser import HTMLParser
from pathlib import Path
import json
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.language = None
        self.ids = set()
        self.links = []
        self.alternates = {}
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == "html":
            self.language = attributes.get("lang")
        if "id" in attributes:
            self.ids.add(attributes["id"])
        if tag in ("a", "link", "script", "img"):
            target = attributes.get("href") or attributes.get("src")
            if target:
                self.links.append(target)
        if tag == "a" and "hreflang" in attributes:
            self.alternates[attributes["hreflang"]] = attributes.get("href", "")


def nav_paths(value):
    if isinstance(value, dict):
        for child in value.values():
            yield from nav_paths(child)
    elif isinstance(value, list):
        for child in value:
            yield from nav_paths(child)
    elif isinstance(value, str):
        yield value


def resolve_link(page, target):
    url = urlsplit(target)
    if url.scheme or url.netloc:
        return None, ""
    if url.path.startswith("/"):
        # Generated site_url paths include the GitHub Pages repository prefix.
        path = unquote(url.path)
        prefix = "/ai-development-guide/"
        destination = SITE / (path[len(prefix):] if path.startswith(prefix) else path.lstrip("/"))
    else:
        destination = page.parent / unquote(url.path) if url.path else page
    destination = destination.resolve()
    if destination.is_dir():
        destination /= "index.html"
    return destination, unquote(url.fragment)


pages = {path.resolve(): Page(path) for path in SITE.rglob("*.html")}
if not pages:
    raise SystemExit("No built pages found; run scripts/build_docs.py first")

for path, page in pages.items():
    for target in page.links:
        destination, fragment = resolve_link(path, target)
        if destination is None:
            continue
        if not destination.is_relative_to(SITE.resolve()) or not destination.is_file():
            errors.append(f"{path.relative_to(SITE)}: missing local target: {target}")
        elif fragment and destination.suffix == ".html" and destination in pages:
            if fragment not in pages[destination].ids:
                errors.append(f"{path.relative_to(SITE)}: missing fragment: {target}")

count = 0
for language, config_name, folder in (
    ("en", "mkdocs.yml", SITE), ("ja", "mkdocs.ja.yml", SITE / "ja")
):
    config = yaml.safe_load((ROOT / config_name).read_text(encoding="utf-8"))
    for source in nav_paths(config["nav"]):
        route = Path() if source == "index.md" else Path(source).with_suffix("")
        path = (folder / route / "index.html").resolve()
        if path not in pages:
            errors.append(f"Missing built page: {path}")
            continue
        page = pages[path]
        count += 1
        if page.language != language:
            errors.append(f"{path}: incorrect HTML language {page.language}")
        for other_language, other_folder in (("en", SITE), ("ja", SITE / "ja")):
            target = page.alternates.get(other_language)
            expected = (other_folder / route / "index.html").resolve()
            actual, _ = resolve_link(path, target) if target is not None else (None, "")
            if actual != expected:
                errors.append(f"{path}: incorrect {other_language} language switch: {target}")
    index = json.loads((folder / "search/search_index.json").read_text(encoding="utf-8"))
    expected_term = "引き継ぎ" if language == "ja" else "handoff"
    if not any(expected_term in item.get("text", "").lower() for item in index["docs"]):
        errors.append(f"{language}: expected search text missing")
    if language not in index["config"]["lang"]:
        errors.append(f"{language}: search language missing")
    for name in ("SPEC", "ENVIRONMENT", "HANDOFF", "WORKING_RULES", "VERIFICATION"):
        path = folder / "assets/templates" / f"{name}.md.txt"
        source = ROOT / "docs" / ("ja" if language == "ja" else "") / "assets/templates" / path.name
        if not path.is_file() or path.read_bytes() != source.read_bytes():
            errors.append(f"{language}: missing or stale download: {name}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {count} guide pages, local links and fragments, language switches, search indexes, downloads")
