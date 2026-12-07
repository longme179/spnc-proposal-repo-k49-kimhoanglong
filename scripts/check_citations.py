#!/usr/bin/env python3
"""Audit word counts, in-text vs reference parity, APA 7th basics, and anti-drift focus."""
import argparse
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MANUSCRIPT_DIR = os.path.join(ROOT, "manuscript")
RESEARCH_DIR = os.path.join(ROOT, "research")
LOCAL_MAP_PATH = os.path.join(RESEARCH_DIR, "LOCAL_PAPER_MAP.json")

PLACEHOLDER_RE = re.compile(r"(\[TODO|\[insert|\?\?\?|\[TBD|\[placeholder)", re.IGNORECASE)
YEAR_RE = r"(?:19|20)\d{2}[a-z]?"
SURNAME = r"[A-Z\u00C0-\u00D6\u00D8-\u00DE\u0100-\u024F][A-Za-z\u00C0-\u00D6\u00D8-\u00F6\u00F8-\u024F\u1E00-\u1EFF'\-]+"
COMPOUND_SURNAME = rf"{SURNAME}(?:\s+{SURNAME})?"
AUTHOR_SEG = rf"{COMPOUND_SURNAME}(?:\s+(?:&|and)\s+{COMPOUND_SURNAME}|\s+et\s+al\.)?"
NARRATIVE_RE = re.compile(rf"\b({AUTHOR_SEG})(?:'s|’s)?\s*\(({YEAR_RE}(?:\s*,\s*{YEAR_RE})*)\)")
PAREN_GROUP_RE = re.compile(r"\(([^()]*?(?:19|20)\d{2}[a-z]?[^()]*?)\)")
PAREN_ITEM_RE = re.compile(rf"({AUTHOR_SEG}),\s*({YEAR_RE}(?:\s*,\s*{YEAR_RE})*)")


def strip_md(text: str) -> str:
    text = re.sub(r"```mermaid.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"^#+\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text


def count_words(text: str) -> int:
    clean = strip_md(text)
    return len(re.findall(r"\b[\w'\-]+\b", clean))


STOPWORDS = {
    "As", "In", "Under", "Following", "For", "Per", "Like", "Unlike",
    "While", "When", "Since", "Although", "Though", "Because", "Where",
    "See", "From", "Through", "Beyond", "Within", "Across", "Between",
    "Among", "Despite", "Given", "Building", "Drawing", "Extending",
    "Administering", "Connecting", "Validating",
}


def first_surname(author_str: str) -> str:
    s = author_str.strip()
    s = re.sub(r"^(?:e\.g\.|i\.e\.|see|cf\.|cited in)\s*,?\s*", "", s, flags=re.IGNORECASE).strip()
    s = re.sub(r"(?:'s|’s)$", "", s)
    # Drop trailing "et al." or "& ..." / "and ..."
    s = re.split(r"\s+(?:et\s+al\.|&|and)\b", s)[0].strip()
    tokens = s.split()
    while len(tokens) > 1 and tokens[0].rstrip(",") in STOPWORDS:
        tokens.pop(0)
    return tokens[0].rstrip(",")


def extract_citations(text: str) -> set[tuple[str, str]]:
    found: set[tuple[str, str]] = set()
    for m in NARRATIVE_RE.finditer(text):
        sn = first_surname(m.group(1))
        for yr in re.findall(YEAR_RE, m.group(2)):
            found.add((sn, yr))
    for grp in PAREN_GROUP_RE.finditer(text):
        inner = grp.group(1)
        for item in inner.split(";"):
            m = PAREN_ITEM_RE.search(item)
            if m:
                sn = first_surname(m.group(1))
                for yr in re.findall(YEAR_RE, m.group(2)):
                    found.add((sn, yr))
    return found


def parse_references(ref_path: str) -> list[tuple[str, str, str]]:
    if not os.path.exists(ref_path):
        return []
    entries = []
    with open(ref_path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith(">") or s.startswith("---"):
                continue
            m = re.match(rf"^({SURNAME}).*?\(({YEAR_RE})(?:,[^)]*)?\)\.", s)
            if m:
                entries.append((m.group(1), m.group(2), s))
    return entries


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on citation mismatches or placeholders")
    args = parser.parse_args()

    ch1_path = os.path.join(MANUSCRIPT_DIR, "01-introduction.md")
    ch2_path = os.path.join(MANUSCRIPT_DIR, "02-literature-review.md")
    if not os.path.exists(ch2_path):
        ch2a = os.path.join(MANUSCRIPT_DIR, "02a-litrev-foundations.md")
        ch2b = os.path.join(MANUSCRIPT_DIR, "02b-litrev-factors.md")
        ch2_text = ""
        for p in (ch2a, ch2b):
            if os.path.exists(p):
                with open(p, encoding="utf-8") as f:
                    ch2_text += "\n" + f.read()
    else:
        with open(ch2_path, encoding="utf-8") as f:
            ch2_text = f.read()

    ch1_text = open(ch1_path, encoding="utf-8").read() if os.path.exists(ch1_path) else ""
    ref_path = os.path.join(MANUSCRIPT_DIR, "06-references.md")
    refs = parse_references(ref_path)

    ch1_words = count_words(ch1_text)
    ch2_words = count_words(ch2_text)
    print(f"Word counts: Ch1={ch1_words} (target 650-850), Ch2={ch2_words} (target 5600-6800), Total={ch1_words + ch2_words}")

    all_body = ch1_text + "\n" + ch2_text

    # Humanizer tell diagnostics (informational)
    em_dashes = all_body.count("\u2014")
    ai_words = re.findall(
        r"\b(?:additionally|bolstered|crucial|delve|enduring|enhance|enhances|enhanced|garner|highlight|highlights|highlighted|highlighting|interplay|intricate|intricacies|landscape|meticulous|meticulously|pivotal|robust|showcase|showcases|showcasing|tapestry|testament|underscore|underscores|underscored|underscoring|vibrant)\b",
        all_body,
        re.I,
    )
    not_x_but_y = re.findall(r"\b(?:not\s+(?:merely|just|only)|rather\s+than\s+merely)\b", all_body, re.I)
    print(f"Humanizer diagnostics: em_dashes={em_dashes}, stock_ai_words={len(ai_words)} ({sorted(set(w.lower() for w in ai_words))[:12]}), not_merely_staging={len(not_x_but_y)}")

    cited = extract_citations(all_body)
    ref_keys = {(s, y) for s, y, _ in refs}

    orphans = sorted(cited - ref_keys)
    uncited = sorted(ref_keys - cited)
    placeholders = PLACEHOLDER_RE.findall(all_body)

    # Anti-drift check
    factor_hits = len(re.findall(r"\b(?:anxiety-provoking|factor|factors|trigger|triggers|source|sources|stressor|stressors)\b", all_body, re.I))
    level_hits = len(re.findall(r"\blevels?\s+of\s+anxiety\b|\banxiety\s+levels?\b", all_body, re.I))
    print(f"References parsed: {len(refs)} (unique keys: {len(ref_keys)})")
    print(f"Unique in-text citation keys: {len(cited)}")
    print(f"Orphan in-text citations (missing in 06-references.md): {len(orphans)} -> {orphans}")
    print(f"Uncited references (in 06-references.md but not in Ch1/Ch2): {len(uncited)} -> {uncited}")
    print(f"Placeholders found: {len(placeholders)} -> {placeholders}")
    print(f"Anti-drift ratio: factor/trigger/source terms={factor_hits} vs 'anxiety level(s)'={level_hits}")

    # Alphabetical check
    surnames_lower = [s.lower() for s, _, _ in refs]
    non_alpha = [refs[i][0] for i in range(1, len(surnames_lower)) if surnames_lower[i] < surnames_lower[i - 1]]
    print(f"Alphabetical order violations in 06-references.md: {non_alpha}")

    # Strict 100% local-file-backed citation check
    non_local: list[tuple[str, str]] = []
    broken_local: list[str] = []
    if os.path.exists(LOCAL_MAP_PATH):
        lmap = json.load(open(LOCAL_MAP_PATH, encoding="utf-8"))
        entries_by_key: dict[tuple[str, str], list[dict]] = {}
        for item in lmap.get("sources", []):
            k = (item["first_surname"], str(item["year"]))
            entries_by_key.setdefault(k, []).append(item)
        used_keys = cited | ref_keys
        non_local = sorted(used_keys - set(entries_by_key.keys()))
        for k in sorted(used_keys & set(entries_by_key.keys())):
            for item in entries_by_key[k]:
                fp = os.path.join(RESEARCH_DIR, "papers", item["file"])
                ep = os.path.join(RESEARCH_DIR, "extracted", item["extracted"])
                if not os.path.exists(fp) or os.path.getsize(fp) < 3000:
                    broken_local.append(f"MISSING_OR_TINY_PAPER:{item['file']}")
                elif fp.lower().endswith(".pdf"):
                    with open(fp, "rb") as f:
                        if not f.read(5).startswith(b"%PDF-"):
                            broken_local.append(f"INVALID_PDF:{item['file']}")
                if not os.path.exists(ep) or os.path.getsize(ep) < 3000:
                    broken_local.append(f"MISSING_OR_TINY_EXTRACT:{item['extracted']}")
    else:
        broken_local.append("MISSING_LOCAL_PAPER_MAP.json")

    print(f"Non-local citations (NO file in research/papers/): {len(non_local)} -> {non_local}")
    print(f"Broken/missing local files: {len(broken_local)} -> {broken_local}")

    if args.strict and (
        orphans
        or uncited
        or placeholders
        or non_alpha
        or non_local
        or broken_local
        or em_dashes > 0
        or len(ai_words) > 0
        or len(not_x_but_y) > 0
    ):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
