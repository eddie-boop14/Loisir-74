#!/usr/bin/env python3
"""Google-scope gate (owner's ruling, 7 Dec 2026).

"Only leave English and French for google, the rest goes noindex. Let it all
open on Bing."

Fails the build unless _headers carries, for every published language tree
other than French (the root) and English, a rule
    /<lang>/*
      X-Robots-Tag: googlebot: noindex
and unless French and English carry no such rule. The directive names
Googlebot, so Bing and AI crawlers keep indexing every language.

A language added to data/languages.json is therefore out of Google until
someone deliberately adds it to GOOGLE_LANGS below.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import locales  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GOOGLE_LANGS = {"fr", "en"}
RULE = re.compile(r"^/([a-z]{2})/\*\s*\n\s+X-Robots-Tag:\s*googlebot:\s*noindex\s*$", re.M)


def main():
    text = (ROOT / "_headers").read_text(encoding="utf-8")
    covered = set(RULE.findall(text))
    trees = {l for l in locales.ALL_SUBDIR_LANGS if (ROOT / l / "index.html").is_file()}
    missing = sorted(trees - GOOGLE_LANGS - covered)
    wrong = sorted(covered & GOOGLE_LANGS)
    if missing or wrong:
        if missing:
            print(f"FAIL google scope: no googlebot noindex for {missing}")
        if wrong:
            print(f"FAIL google scope: {wrong} must stay indexable by Google")
        return 1
    print(f"google scope: Google indexes {sorted(GOOGLE_LANGS)}; googlebot noindex on "
          f"{sorted(covered)}; Bing indexes all")
    return 0


if __name__ == "__main__":
    sys.exit(main())
