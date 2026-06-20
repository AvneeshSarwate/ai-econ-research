#!/usr/bin/env python3
"""
Build data.js from summaries/*.md (+ sources.json + syllabus.md).

Output: data.js  ->  const DATA = [...]; const SYLLABUS_HTML = "..."; const META = {...};
Loaded by index.html via <script src> so it works over file:// without fetch/CORS.

This script prints only small diagnostics (counts) -- never the full corpus.
"""
import json, re, os, sys
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SUMDIR = os.path.join(ROOT, "summaries")

# ---------------------------------------------------------------- frontmatter
def parse_md(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
    if not m:
        return None
    fm_text, body = m.group(1), m.group(2).strip()
    fm = {}
    pending = None  # key currently collecting a block list
    for line in fm_text.split("\n"):
        if not line.strip():
            continue
        block = re.match(r"^\s+-\s+(.*)$", line)
        if block and pending:
            fm[pending].append(_unquote(block.group(1)))
            continue
        kv = re.match(r"^([A-Za-z_][\w]*):\s*(.*)$", line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        pending = None
        if val == "":
            fm[key] = []        # start of a block list
            pending = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            fm[key] = [_unquote(x) for x in _split_top(inner)] if inner else []
        else:
            fm[key] = _scalar(_unquote(val))
    return fm, body

def _unquote(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        s = s[1:-1]
    return s.strip()

def _split_top(s):
    return [p.strip() for p in s.split(",") if p.strip()]

def _scalar(s):
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s

# ---------------------------------------------------------------- body -> html
def body_html(text):
    paras = re.split(r"\n\s*\n", text.strip())
    out = []
    for p in paras:
        p = escape(p.replace("\n", " "))
        p = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", p)   # *italics*
        out.append(f"<p>{p}</p>")
    return "\n".join(out)

# ---------------------------------------------------------------- load sources
src_db = json.load(open(os.path.join(ROOT, "sources.json"), encoding="utf-8"))
src_by_slug = {s["slug"]: s for s in src_db["sources"]}

records = []
for slug, s in src_by_slug.items():
    fpath = os.path.join(SUMDIR, slug + ".md")
    if not os.path.exists(fpath):
        print(f"  !! missing summary file for {slug}", file=sys.stderr)
        continue
    fm, body = parse_md(fpath)
    rec = {
        "id": s.get("id"),
        "slug": slug,
        "title": fm.get("title") or s.get("title"),
        "authors": fm.get("authors") or s.get("authors"),
        "year": fm.get("year") or s.get("year"),
        "venue": s.get("venue", ""),
        "type": s.get("type", ""),
        "syllabus_part": fm.get("syllabus_part") or s.get("syllabus_part"),
        "tags": fm.get("tags") or s.get("tags", []),
        "key_concepts": fm.get("key_concepts", []),
        "relevance_hook": fm.get("relevance_hook", ""),
        "lens": fm.get("material_or_geopolitical", "neither/other"),
        "confidence": fm.get("confidence", ""),
        "sources_consulted": fm.get("sources_consulted", []),
        "additional_works": s.get("additional_works", []),
        "related_debate": s.get("related_debate", []),
        "syllabus_note": s.get("syllabus_note", ""),
        "summary_html": body_html(body),
        "word_count": len(body.split()),
    }
    records.append(rec)

records.sort(key=lambda r: r["id"] or 0)

# ---------------------------------------------------------------- match keys for syllabus auto-linking
STOP = set("the a an of and or to in on for with from into over under between as is are be by its their our your this that these those it not but his her not within at than then so".split())
GENERIC = set("technology technologies technological economic economics growth history historical modern american america age work works world new future rise fall making great global century machine machines industrial revolution political power society social".split())

def surnames(authors):
    authors = re.sub(r"\([^)]*\)", " ", authors)
    authors = authors.replace("et al.", " ").replace("eds.", " ").replace("ed.", " ")
    res = []
    for part in re.split(r"&|,| and ", authors):
        part = part.strip().strip(".")
        words = [w for w in re.split(r"\s+", part) if w]
        if not words:
            continue
        last = words[-1].strip(".")
        if len(last) >= 3 and last[0].isalpha():
            res.append(last)
    return res

def title_terms(*titles):
    out = set()
    for t in titles:
        t = (t or "").lower()
        t = re.sub(r"[^a-z0-9\s'\-]", " ", t)
        for w in re.split(r"\s+", t):
            w = w.strip("-'")
            if len(w) >= 4 and w not in STOP and w not in GENERIC:
                out.add(w)
    return out

for s in src_db["sources"]:
    s["_surn"] = surnames(s.get("authors", ""))
    yrs = set()
    if isinstance(s.get("year"), int):
        yrs.add(s["year"])
    extra_titles = []
    for w in s.get("additional_works", []):
        if isinstance(w.get("year"), int):
            yrs.add(w["year"])
        extra_titles.append(w.get("title", ""))
    s["_years"] = yrs
    s["_terms"] = title_terms(s.get("title", ""), *extra_titles)

def best_match(seg):
    best, best_score = None, 0
    for s in src_db["sources"]:
        if not any(re.search(r"\b" + re.escape(sn) + r"\b", seg, re.I) for sn in s["_surn"]):
            continue
        yh = any(re.search(r"\b" + str(y) + r"\b", seg) for y in s["_years"])
        th = sum(1 for term in s["_terms"] if term in seg.lower())
        if not (yh or th >= 1):
            continue
        score = (2 if yh else 0) + th
        if score > best_score:
            best, best_score = s, score
    return best

# ---------------------------------------------------------------- syllabus -> html
TAGRE = re.compile(r"\*\*\[([^\]]+)\]\*\*")
def inline(text):
    t = escape(text)
    t = TAGRE.sub(lambda m: "".join(
        f'<span class="tag-inline">{escape(x.strip())}</span>' for x in m.group(1).split("/")
    ), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t

def candidates_strict(seg):
    """All sources matching by surname AND >=1 title word (for prose paragraphs)."""
    res = []
    for s in src_db["sources"]:
        if not any(re.search(r"\b" + re.escape(sn) + r"\b", seg, re.I) for sn in s["_surn"]):
            continue
        th = sum(1 for term in s["_terms"] if term in seg.lower())
        if th >= 1:
            res.append((th, s["id"], s["slug"]))
    res.sort()
    return [slug for _, _, slug in res]

def link_chips(text, seen, mode):
    """Return (anchor_id_attr, chips_html) of matched-source chips for a block."""
    if mode == "li":
        segs = re.split(r"→|;", text) if "→" in text else [text]
        slugs = []
        for seg in segs:
            s = best_match(seg)
            if s and s["slug"] not in slugs:
                slugs.append(s["slug"])
    else:  # paragraph: split into sentences, strict matching only
        slugs = []
        for seg in re.split(r"(?<=[.!?])\s+|→|;", text):
            for slug in candidates_strict(seg):
                if slug not in slugs:
                    slugs.append(slug)
    chips = ""
    for slug in slugs:
        idattr = ""
        if slug not in seen:
            seen[slug] = True
            idattr = f' id="src-{slug}"'   # one scroll-anchor per source, on its first chip
        title = src_by_slug[slug]["title"]
        short = re.sub(r":.*$", "", title)
        chips += (f'<a class="src-chip"{idattr} data-slug="{slug}" href="#" '
                  f'title="{escape(title)}" role="button">{escape(short[:30])}{"…" if len(short)>30 else ""} ↗</a>')
    if chips:
        chips = f'<span class="src-chips">{chips}</span>'
    return chips

def item_with_links(text, seen):
    return f"<li>{inline(text)}{link_chips(text, seen, 'li')}</li>"

def render_syllabus(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    out, seen = [], {}
    list_type = None        # 'ul' / 'ol' / None
    seen_title = seen_hr = False
    in_hero = False

    def close_list():
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>")
            list_type = None

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if stripped == "---":
            close_list()
            if in_hero:
                out.append("</header>")
                in_hero = False
            seen_hr = True
            out.append('<hr class="rule">')
            i += 1; continue

        if not stripped:
            close_list()
            i += 1; continue

        h = re.match(r"^(#{1,3})\s+(.*)$", line)
        if h:
            close_list()
            level, content = len(h.group(1)), h.group(2)
            if level == 1 and not seen_title:
                seen_title = True
                in_hero = True
                out.append('<header class="doc-hero">')
                out.append('<div class="cascade" aria-hidden="true">'
                           + "".join(f'<span style="--i:{k}"></span>' for k in range(7))
                           + "</div>")
                out.append(f'<h1 class="doc-title">{inline(content)}</h1>')
            elif level == 3 and in_hero and not seen_hr:
                out.append(f'<p class="doc-subtitle">{inline(content)}</p>')
                out.append('<p class="doc-meta">75 annotated sources · 6 parts · fuzzy search</p>')
            else:
                out.append(f'<h{level} class="doc-h{level}">{inline(content)}</h{level}>')
            i += 1; continue

        ol = re.match(r"^(\d+)\.\s+(.*)$", line)
        ul = re.match(r"^[-*]\s+(.*)$", line)
        if ol:
            if list_type != "ol":
                close_list(); out.append('<ol class="doc-list ol">'); list_type = "ol"
            out.append(item_with_links(ol.group(2), seen))
            i += 1; continue
        if ul:
            if list_type != "ul":
                close_list(); out.append('<ul class="doc-list">'); list_type = "ul"
            out.append(item_with_links(ul.group(1), seen))
            i += 1; continue

        close_list()
        cls = "doc-p"
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            cls = "doc-p doc-coda"
        out.append(f'<p class="{cls}">{inline(stripped)}{link_chips(stripped, seen, "p")}</p>')
        i += 1

    close_list()
    if in_hero:
        out.append("</header>")
    return "\n".join(out), len(seen)

syllabus_html, n_linked = render_syllabus(os.path.join(ROOT, "syllabus.md"))

# ---------------------------------------------------------------- write data.js
meta = {
    "generated": src_db["meta"].get("generated", ""),
    "count": len(records),
    "research_question": src_db["meta"].get("research_question", ""),
}
with open(os.path.join(ROOT, "data.js"), "w", encoding="utf-8") as f:
    f.write("// Auto-generated by build_data.py — do not edit by hand.\n")
    f.write("const META = " + json.dumps(meta, ensure_ascii=False) + ";\n")
    f.write("const DATA = " + json.dumps(records, ensure_ascii=False) + ";\n")
    f.write("const SYLLABUS_HTML = " + json.dumps(syllabus_html, ensure_ascii=False) + ";\n")

# diagnostics only (no corpus dumped)
lens_counts = {}
for r in records:
    lens_counts[r["lens"]] = lens_counts.get(r["lens"], 0) + 1
print(f"records written : {len(records)}")
print(f"syllabus sources auto-linked (distinct): {n_linked}/{len(records)}")
print(f"lens counts     : {lens_counts}")
print(f"data.js bytes   : {os.path.getsize(os.path.join(ROOT,'data.js'))}")
