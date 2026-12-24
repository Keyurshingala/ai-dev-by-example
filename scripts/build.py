#!/usr/bin/env python3
"""Check every guide, then rebuild the guide lists in README.md and SKILL.md.

  python3 scripts/build.py          check the guides and rewrite the lists
  python3 scripts/build.py --check  check only, and fail if a list is out of date
"""
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ai-dev-by-example"
README = ROOT / "README.md"
SKILL = SKILL_DIR / "SKILL.md"
SOURCES = ROOT / "sources.json"

FIELDS = ["title", "tool", "summary", "new", "doc", "added", "checked", "tried"]
SECTIONS = ["What it is", "How to start", "Real examples", "Watch out", "Official docs"]
MAX_WORDS = 600          # per page, without code
MAX_SENTENCE = 25        # words in one sentence
MAX_AVERAGE = 14         # average words per sentence


def split_front_matter(text):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return {}, text
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}, match[2]


def split_sections(body):
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))


def is_date(value):
    try:
        return date.fromisoformat(value) <= date.today() + timedelta(days=1)
    except ValueError:
        return False


def sentences(body):
    """Plain sentences from the page: no code blocks, headings or link addresses."""
    text = re.sub(r"```.*?```", "\n", body, flags=re.S)
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`[^`]*`", "code", text)
    text = re.sub(r"[*_]", "", text)
    for block in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+\.)\s)", text):
        block = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", " ".join(block.split()))
        for sentence in re.split(r"(?<=[.!?:])\s+", block):
            if sentence:
                yield sentence


def github_repo(link):
    """The owner/repo of a github.com link in small letters, or None."""
    url = urlparse(link)
    parts = unquote(url.path).split("/")[1:]
    if url.hostname != "github.com" or len(parts) < 2 or not all(parts[:2]):
        return None
    if "." in parts or ".." in parts:  # a browser would open a different repository
        return None
    return "/".join(parts[:2]).lower()


def is_official(link, hosts, repos):
    url = urlparse(link)
    if url.scheme != "https" or "\\" in unquote(link):
        return False
    if url.hostname == "github.com":  # anyone can publish there, so check the repository
        return github_repo(link) in repos
    return url.hostname in hosts


def check_guide(path, hosts, repos):
    meta, body = split_front_matter(path.read_text(encoding="utf-8"))
    errors = [f"front matter needs `{field}`" for field in FIELDS if not meta.get(field)]
    if errors:
        return meta, errors

    for field in ("added", "checked"):
        if not is_date(meta[field]):
            errors.append(f"`{field}` must be a real date like 2026-12-24, not in the future")
    if meta["tried"] != "no" and not is_date(meta["tried"]):
        errors.append("`tried` must be `no` or the date a person ran the examples")
    if "|" in meta["title"] + meta["summary"] + meta["tool"]:
        errors.append("`|` is not allowed in title, tool or summary, because it breaks the table")
    if len(meta["summary"]) > 140:
        errors.append(f"summary has {len(meta['summary'])} characters, the limit is 140")

    sections = split_sections(body)
    if list(sections) != SECTIONS:
        errors.append("sections must be, in this order: " + ", ".join(SECTIONS))
        return meta, errors

    examples = re.split(r"^### .+$", sections["Real examples"], flags=re.M)[1:]
    if not 2 <= len(examples) <= 3:
        errors.append(f"needs 2 or 3 real examples, found {len(examples)}")
    for number, example in enumerate(examples, 1):
        if "```" not in example:
            errors.append(f"example {number} has nothing to copy: add a code block")

    links = re.findall(r"\]\((https?://[^)\s]+)\)", sections["Official docs"])
    if not links:
        errors.append("the Official docs section needs at least one link")
    for link in links + [meta["doc"]]:
        if not is_official(link, hosts, repos):
            errors.append(f"not an official site or GitHub repository in sources.json: {link}")

    plain = list(sentences(body))
    counts = [len(sentence.split()) for sentence in plain]
    if sum(counts) > MAX_WORDS:
        errors.append(f"page has {sum(counts)} words, the limit is {MAX_WORDS}")
    if sum(counts) / len(counts) > MAX_AVERAGE:
        errors.append(f"average sentence is {sum(counts) / len(counts):.1f} words, the limit is {MAX_AVERAGE}")
    for sentence, count in zip(plain, counts):
        if count > MAX_SENTENCE:
            errors.append(f"sentence has {count} words, the limit is {MAX_SENTENCE}: {sentence[:70]}...")
    if re.search(r"\b(TODO|TBD|FIXME)\b", body):
        errors.append("remove TODO, TBD and FIXME")
    return meta, errors


def check_sources(data):
    errors = []
    if {"github.com", "www.github.com"} & set(data["official_hosts"]):
        errors.append("sources.json: remove github.com from official_hosts, only the repositories in sources are official")
    seen = set()
    for source in data["sources"]:
        for field in ("name", "url"):
            key = (field, source[field].strip().lower().rstrip("/"))
            if key in seen:
                errors.append(f"sources.json: this {field} appears twice: {source[field]}")
            seen.add(key)
        if not source["url"].startswith("https://") or not is_date(source["last_checked"]):
            errors.append(f"sources.json: check the url and last_checked of {source['name']}")
    return errors


def replace_between(text, name, content):
    pattern = rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)"
    new, count = re.subn(pattern, lambda m: m[1] + content + m[2], text, flags=re.S)
    if count != 1:
        sys.exit(f"Could not find one pair of {name}:start and {name}:end markers")
    return new


def main():
    check_only = "--check" in sys.argv[1:]
    data = json.loads(SOURCES.read_text(encoding="utf-8"))
    problems = check_sources(data)
    hosts = set(data["official_hosts"])
    repos = {github_repo(source["url"]) for source in data["sources"]} - {None}
    guides = []
    for path in sorted((SKILL_DIR / "guides").glob("*.md")):
        meta, errors = check_guide(path, hosts, repos)
        problems += [f"{path.name}: {error}" for error in errors]
        guides.append((path.name, meta))
    if problems:
        print("\n".join(problems))
        sys.exit(f"\n{len(problems)} problem(s) to fix")

    # Newest first. Guides added on the same day are sorted by tool and title.
    guides.sort(key=lambda g: (g[1]["tool"], g[1]["title"]))
    guides.sort(key=lambda g: g[1]["added"], reverse=True)

    rows = ["| Guide | Tool | What it does | Checked | Tried |", "| --- | --- | --- | --- | --- |"]
    index = ["| Tool | Feature | Page |", "| --- | --- | --- |"]
    for name, meta in guides:
        link = f"skills/ai-dev-by-example/guides/{name}"
        tried = "Not yet" if meta["tried"] == "no" else meta["tried"]
        rows.append(f"| [{meta['title']}]({link}) | {meta['tool']} | {meta['summary']} | {meta['checked']} | {tried} |")
        index.append(f"| {meta['tool']} | {meta['title']}: {meta['summary']} | [guides/{name}](guides/{name}) |")
    tools = ", ".join(sorted({meta["tool"] for _, meta in guides}))

    readme, skill = README.read_text(encoding="utf-8"), SKILL.read_text(encoding="utf-8")
    new_readme = replace_between(readme, "guides", "\n".join(rows) + "\n")
    new_skill = replace_between(skill, "guides", "\n".join(index) + "\n")
    new_skill = re.sub(r'Covers: [^"\n]*"?', f'Covers: {tools}."', new_skill, count=1)

    if not re.search(r'^description: "[^"]+"$', new_skill, re.M):
        sys.exit('SKILL.md: the description must be one line inside "double quotes", or installs fail')

    if check_only:
        if (readme, skill) != (new_readme, new_skill):
            sys.exit("README.md or SKILL.md is out of date. Run: python3 scripts/build.py")
    else:
        README.write_text(new_readme, encoding="utf-8")
        SKILL.write_text(new_skill, encoding="utf-8")
    print(f"OK: {len(guides)} guides")


if __name__ == "__main__":
    main()
