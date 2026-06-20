#!/usr/bin/env python3
"""Generate the syllabus-2 workflow script (two-phase clean summary + addendum).
Usage: python3 generate_wf2.py <BATCH>
Embeds ONLY neutral identity per source (no syllabus_note) so Phase 1 stays clean.
"""
import json, sys, os
ROOT = os.path.dirname(os.path.abspath(__file__))
batch = int(sys.argv[1]) if len(sys.argv) > 1 else 1
src = json.load(open(os.path.join(ROOT, "sources2.json"), encoding="utf-8"))["sources"]
ALL = [{k: s.get(k) for k in ("id", "slug", "title", "authors", "year", "venue", "type")} for s in src]

header = (
    "export const meta = {\n"
    "  name: 'kw-source-summaries',\n"
    "  description: 'Two-phase clean summary + addendum per source (syllabus2: Software Automation & the Knowledge Worker)',\n"
    "  phases: [{ title: 'Summarize batch' }],\n"
    "}\n\n"
    "// ---- BATCH set by generate_wf2.py ----\n"
    f"const BATCH = {batch}\n"
    "const SIZE = 10\n"
    f"const ALL = {json.dumps(ALL, ensure_ascii=False)}\n\n"
)

body = r'''const start = (BATCH - 1) * SIZE
const slice = ALL.slice(start, start + SIZE)
const label = 'Batch ' + BATCH + ' (syllabus2) — sources ' + (start + 1) + '-' + (start + slice.length)

const STATUS_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  properties: {
    slug: { type: 'string' },
    file_path: { type: 'string' },
    summary_words: { type: 'number' },
    addendum_words: { type: 'number' },
    lineage: { type: 'string', enum: ['celebratory', 'critical', 'analytic', 'empirical'] },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
    note: { type: 'string' }
  },
  required: ['slug', 'file_path', 'lineage', 'confidence']
}

function promptFor(s) {
  const yr = s.year ? (' (' + s.year + ')') : ''
  return [
    'You are one agent in a fan-out building an annotated bibliography. You handle exactly ONE source, in TWO strictly ordered phases. The summary must be written BEFORE you ever look at the survey.',
    '',
    'FIRST: read the full instructions at /Users/avneeshsarwate/aiEconResearch/subagent_preamble2.md and follow them EXACTLY.',
    '',
    'YOUR ASSIGNED SOURCE (neutral identity — this is ALL that Phase 1 may know):',
    '- slug: ' + s.slug,
    '- title: ' + s.title + yr,
    '- authors: ' + (s.authors || ''),
    '- venue/type: ' + (s.venue || '') + (s.type ? (' · ' + s.type) : ''),
    '',
    'PHASE 1 (CLEAN SUMMARY): Do NOT open syllabus2.md and do NOT open sources2.json. Do NOT assume any "project angle." Research the source on the web (2-4 targeted searches, then fetch and read 1-2 authoritative sources), then WRITE the file /Users/avneeshsarwate/aiEconResearch/summaries2/' + s.slug + '.md containing the Phase-1 YAML frontmatter + a neutral, framing-agnostic "## Summary" of ~150-190 words, exactly as the preamble specifies. The summary is final once written.',
    '',
    'PHASE 2 (ADDENDUM): Only after that file exists, read /Users/avneeshsarwate/aiEconResearch/syllabus2.md (the top "Framing" section and your source\'s Part) and your source\'s entry (the object whose slug is "' + s.slug + '") in /Users/avneeshsarwate/aiEconResearch/sources2.json — its "syllabus_note" is the curator\'s prescribed connection. Then use the Edit tool to APPEND a "## Addendum — Relation to the core topic" of ~90-140 words and add the Phase-2 frontmatter keys (syllabus_part, tags, lineage, connection_hook). Engage the prescribed note (confirm/sharpen/push back) but do NOT merely restate it, and do NOT alter the Summary text.',
    '',
    'TOOLS: to do web research, first load the web tools — call ToolSearch with the query "select:WebSearch,WebFetch" — then use WebSearch and WebFetch. Use Read, Write, and Edit for files.',
    '',
    'Return ONLY the status object: slug, file_path, summary_words, addendum_words, lineage, confidence.'
  ].join('\n')
}

phase('Summarize batch')
log(label + ': launching ' + slice.length + ' agents -> ' + slice.map(function (b) { return b.slug }).join(', '))

const results = await parallel(slice.map(function (s) {
  return function () {
    return agent(promptFor(s), { label: s.slug, schema: STATUS_SCHEMA, phase: 'Summarize batch' })
  }
}))

const ok = results.filter(Boolean)
log(label + ' complete: ' + ok.length + '/' + slice.length + ' agents returned a status')
return { batchLabel: label, total: slice.length, succeeded: ok.length, results: results }
'''

out = os.path.join(ROOT, "wf_syllabus2.js")
open(out, "w", encoding="utf-8").write(header + body)
print(f"wrote {out} for BATCH={batch}; ALL has {len(ALL)} sources; this batch = "
      f"{[a['slug'] for a in ALL[(batch-1)*10:(batch-1)*10+10]]}")
