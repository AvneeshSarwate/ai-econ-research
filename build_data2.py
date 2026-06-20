#!/usr/bin/env python3
"""
Build data2.js from summaries2/*.md (+ sources2.json + syllabus2.md).
Output: data2.js -> const META / const DATA / const SYLLABUS_HTML
Each record carries TWO bodies: summary_html (clean) and addendum_html (relation to topic).
Prints only counts — never the corpus.
"""
import json, re, os, sys
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SUMDIR = os.path.join(ROOT, "summaries2")

# ---------------------------------------------------------------- frontmatter
def parse_md(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
    if not m:
        return None
    fm_text, body = m.group(1), m.group(2).strip()
    fm, pending = {}, None
    for line in fm_text.split("\n"):
        if not line.strip():
            continue
        block = re.match(r"^\s+-\s+(.*)$", line)
        if block and pending:
            fm[pending].append(_unquote(block.group(1))); continue
        kv = re.match(r"^([A-Za-z_][\w]*):\s*(.*)$", line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        pending = None
        if val == "":
            fm[key] = []; pending = key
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
    return int(s) if re.fullmatch(r"-?\d+", s) else s

# ---------------------------------------------------------------- body -> html
def body_html(text):
    out = []
    for p in re.split(r"\n\s*\n", text.strip()):
        if not p.strip():
            continue
        p = escape(p.replace("\n", " "))
        p = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", p)
        out.append(f"<p>{p}</p>")
    return "\n".join(out)

def split_sections(body):
    sections = {}
    for chunk in re.split(r"^##\s+", body, flags=re.M):
        if not chunk.strip():
            continue
        head, _, rest = chunk.partition("\n")
        sections[head.strip().lower()] = rest.strip()
    summary = sections.get("summary", "")
    addendum = next((v for k, v in sections.items() if k.startswith("addendum")), "")
    return summary, addendum

# ---------------------------------------------------------------- load sources
src_db = json.load(open(os.path.join(ROOT, "sources2.json"), encoding="utf-8"))
src_by_slug = {s["slug"]: s for s in src_db["sources"]}

records = []
for slug, s in src_by_slug.items():
    fpath = os.path.join(SUMDIR, slug + ".md")
    if not os.path.exists(fpath):
        print(f"  !! missing summary file for {slug}", file=sys.stderr); continue
    fm, body = parse_md(fpath)
    summary_md, addendum_md = split_sections(body)
    records.append({
        "id": s.get("id"),
        "slug": slug,
        "title": fm.get("title") or s.get("title"),
        "authors": fm.get("authors") or s.get("authors"),
        "year": fm.get("year") or s.get("year"),
        "venue": fm.get("venue") or s.get("venue", ""),
        "type": fm.get("type") or s.get("type", ""),
        "syllabus_part": fm.get("syllabus_part") or s.get("syllabus_part"),
        "tags": fm.get("tags") or s.get("tags", []),
        "key_concepts": fm.get("key_concepts", []),
        "connection_hook": fm.get("connection_hook", ""),
        "lineage": fm.get("lineage", "analytic"),
        "confidence": fm.get("confidence", ""),
        "sources_consulted": fm.get("sources_consulted", []),
        "additional_works": s.get("additional_works", []),
        "related_debate": s.get("related_debate", []),
        "syllabus_note": s.get("syllabus_note", ""),
        "carried_over": bool(s.get("carried_over")),
        "summary_html": body_html(summary_md),
        "addendum_html": body_html(addendum_md),
        "summary_words": len(summary_md.split()),
        "addendum_words": len(addendum_md.split()),
    })

records.sort(key=lambda r: r["id"] or 0)

# ---------------------------------------------------------------- syllabus auto-linking
STOP = set("the a an of and or to in on for with from into over under between as is are be by its their our your this that these those it not but his her within at than then so".split())
GENERIC = set("technology technologies technological economic economics growth history historical modern american america age work works world new future rise fall making global century machine machines political society social knowledge worker workers labor information".split())

def surnames(authors):
    authors = re.sub(r"\([^)]*\)", " ", authors)
    authors = authors.replace("et al.", " ").replace("eds.", " ").replace("ed.", " ")
    res = []
    for part in re.split(r"&|,|;| and ", authors):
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
    segl = seg.lower()
    for s in src_db["sources"]:
        th = sum(1 for t in s["_terms"] if t in segl)
        if s["_surn"]:
            if not any(re.search(r"\b" + re.escape(sn) + r"\b", seg, re.I) for sn in s["_surn"]):
                continue
            yh = any(re.search(r"\b" + str(y) + r"\b", seg) for y in s["_years"])
            if not (yh or th >= 1):
                continue
            score = (2 if yh else 0) + th
        else:                                  # surnameless entry (e.g. the term itself)
            if th < 2:
                continue
            score = th
        if score > best_score:
            best, best_score = s, score
    return best

def candidates_strict(seg):
    res = []
    for s in src_db["sources"]:
        if not s["_surn"]:
            continue
        if not any(re.search(r"\b" + re.escape(sn) + r"\b", seg, re.I) for sn in s["_surn"]):
            continue
        th = sum(1 for t in s["_terms"] if t in seg.lower())
        if th >= 1:
            res.append((th, s["id"], s["slug"]))
    res.sort()
    return [slug for _, _, slug in res]

def link_chips(text, seen, mode):
    if mode == "li":
        segs = re.split(r"→|;", text) if "→" in text else [text]
        slugs = []
        for seg in segs:
            b = best_match(seg)
            if b and b["slug"] not in slugs:
                slugs.append(b["slug"])
            # also link any co-cited source (its surname AND a year both appear)
            for s in src_db["sources"]:
                if s["slug"] in slugs or not s["_surn"]:
                    continue
                if any(re.search(r"\b" + re.escape(sn) + r"\b", seg, re.I) for sn in s["_surn"]) \
                   and any(re.search(r"\b" + str(y) + r"\b", seg) for y in s["_years"]):
                    slugs.append(s["slug"])
    else:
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
            idattr = f' id="src-{slug}"'
        title = src_by_slug[slug]["title"]
        short = re.sub(r":.*$", "", re.sub(r'^"|"$', "", title))
        chips += (f'<a class="src-chip"{idattr} data-slug="{slug}" href="#" '
                  f'title="{escape(title)}" role="button">{escape(short[:28])}{"…" if len(short)>28 else ""} ↗</a>')
    return f'<span class="src-chips">{chips}</span>' if chips else ""

# ---------------------------------------------------------------- syllabus -> html
TAGRE = re.compile(r"\*\*\[([^\]]+)\]\*\*")
def inline(text):
    t = escape(text)
    t = TAGRE.sub(lambda m: "".join(
        f'<span class="tag-inline">{escape(x.strip())}</span>' for x in m.group(1).split("/")), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t

def render_syllabus(path):
    # syllabus2.md is hard-wrapped; merge soft-wrapped continuation lines into logical blocks first.
    raw = open(path, encoding="utf-8").read().split("\n")
    lines = []
    for r in raw:
        st = r.strip()
        if st == "":
            lines.append("")
        elif re.match(r"^(#{1,3}\s|---$|[-*]\s|\d+\.\s)", st):
            lines.append(st)                       # new block start
        elif lines and lines[-1] != "" and not re.match(r"^(#{1,3}\s|---$)", lines[-1]):
            lines[-1] = lines[-1] + " " + st       # soft-wrap continuation
        else:
            lines.append(st)
    out, seen = [], {}
    list_type = None
    seen_title = seen_hr = in_hero = False

    def close_list():
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>"); list_type = None

    i = 0
    while i < len(lines):
        line = lines[i].rstrip(); stripped = line.strip()
        if stripped == "---":
            close_list()
            if in_hero:
                out.append("</header>"); in_hero = False
            seen_hr = True; out.append('<hr class="rule">'); i += 1; continue
        if not stripped:
            close_list(); i += 1; continue
        h = re.match(r"^(#{1,3})\s+(.*)$", line)
        if h:
            close_list(); level, content = len(h.group(1)), h.group(2)
            if level == 1 and not seen_title:
                seen_title = True; in_hero = True
                out.append('<header class="doc-hero">')
                out.append('<div class="cascade" aria-hidden="true">'
                           + "".join(f'<span style="--i:{k}"></span>' for k in range(7)) + "</div>")
                out.append(f'<h1 class="doc-title">{inline(content)}</h1>')
            elif level == 3 and in_hero and not seen_hr:
                out.append(f'<p class="doc-subtitle">{inline(content)}</p>')
                out.append('<p class="doc-meta">47 annotated sources · 5 parts · clean summary + addendum</p>')
            else:
                out.append(f'<h{level} class="doc-h{level}">{inline(content)}</h{level}>')
            i += 1; continue
        ol = re.match(r"^(\d+)\.\s+(.*)$", line); ul = re.match(r"^[-*]\s+(.*)$", line)
        if ol:
            if list_type != "ol":
                close_list(); out.append('<ol class="doc-list ol">'); list_type = "ol"
            out.append(f"<li>{inline(ol.group(2))}{link_chips(ol.group(2), seen, 'li')}</li>"); i += 1; continue
        if ul:
            if list_type != "ul":
                close_list(); out.append('<ul class="doc-list">'); list_type = "ul"
            out.append(f"<li>{inline(ul.group(1))}{link_chips(ul.group(1), seen, 'li')}</li>"); i += 1; continue
        close_list()
        cls = "doc-p doc-coda" if (stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**")) else "doc-p"
        out.append(f'<p class="{cls}">{inline(stripped)}{link_chips(stripped, seen, "p")}</p>')
        i += 1
    close_list()
    if in_hero:
        out.append("</header>")
    return "\n".join(out), len(seen)

syllabus_html, n_linked = render_syllabus(os.path.join(ROOT, "syllabus2.md"))

# ---------------------------------------------------------------- write
meta = {
    "generated": src_db["meta"].get("generated", ""),
    "count": len(records),
    "title": src_db["meta"].get("title", ""),
    "core_topic": src_db["meta"].get("core_topic", ""),
}
with open(os.path.join(ROOT, "data2.js"), "w", encoding="utf-8") as f:
    f.write("// Auto-generated by build_data2.py — do not edit by hand.\n")
    f.write("const META = " + json.dumps(meta, ensure_ascii=False) + ";\n")
    f.write("const DATA = " + json.dumps(records, ensure_ascii=False) + ";\n")
    f.write("const SYLLABUS_HTML = " + json.dumps(syllabus_html, ensure_ascii=False) + ";\n")

from collections import Counter
print("records:", len(records))
print("auto-linked (distinct):", f"{n_linked}/{len(records)}")
print("lineage:", dict(Counter(r["lineage"] for r in records)))
print("data2.js bytes:", os.path.getsize(os.path.join(ROOT, "data2.js")))
