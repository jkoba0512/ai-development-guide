"""Check both editions' navigation, links, anchors, templates, and shared examples."""
from functools import lru_cache
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown import Markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
errors = []


def nav_paths(value):
    if isinstance(value, dict):
        for child in value.values():
            yield from nav_paths(child)
    elif isinstance(value, list):
        for child in value:
            yield from nav_paths(child)
    elif isinstance(value, str):
        yield value


@lru_cache(maxsize=None)
def anchors_for(path):
    # Render explicit heading IDs and legacy HTML anchors as MkDocs does.
    renderer = Markdown(extensions=["toc", "attr_list", "pymdownx.superfences"])
    html = renderer.convert(path.read_text(encoding="utf-8"))
    return set(re.findall(r'\bid="([^"]+)"', html))


editions = (("en", DOCS, "mkdocs.yml"), ("ja", DOCS / "ja", "mkdocs.ja.yml"))
page_sets = {}
for language, folder, config_name in editions:
    config = yaml.safe_load((ROOT / config_name).read_text(encoding="utf-8"))
    pages = [
        path for path in folder.rglob("*.md")
        if language != "en" or not path.is_relative_to(DOCS / "ja")
    ]
    page_sets[language] = {path.relative_to(folder) for path in pages}
    navigation = list(nav_paths(config["nav"]))
    if set(navigation) != {str(path) for path in page_sets[language]}:
        errors.append(f"{language}: navigation and page set differ")
    for path in navigation:
        if not (folder / path).is_file():
            errors.append(f"{language}: missing navigation page {path}")
    for page in pages:
        text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"!?(?:\[[^\]]*\])\(([^\s)]+)\)", text):
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            destination = (page.parent / unquote(url.path)).resolve() if url.path else page
            if not destination.is_relative_to(DOCS.resolve()):
                errors.append(f"{page.relative_to(DOCS)}: outside docs: {target}")
            elif not destination.is_file():
                errors.append(f"{page.relative_to(DOCS)}: missing: {target}")
            elif url.fragment and destination.suffix == ".md":
                if unquote(url.fragment) not in anchors_for(destination):
                    errors.append(f"{page.relative_to(DOCS)}: missing anchor: {target}")
    for name in ("SPEC", "ENVIRONMENT", "VERIFICATION", "HANDOFF", "WORKING_RULES"):
        if not (folder / "assets" / "templates" / f"{name}.md.txt").is_file():
            errors.append(f"{language}: missing template: {name}")
    print(f"{language}: {len(pages)} pages, navigation, links, 5 required templates")

if page_sets["en"] != page_sets["ja"]:
    errors.append("English and Japanese page sets differ")
for filename in ("study_stats.py", "test_study_stats.py"):
    if (DOCS / "assets/example" / filename).read_bytes() != (
        DOCS / "ja/assets/example" / filename
    ).read_bytes():
        errors.append(f"Shared example differs: {filename}")

if errors:
    raise SystemExit("\n".join(errors))
print("OK: both editions, explicit anchors, templates, and shared examples")
