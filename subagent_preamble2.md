# Subagent Preamble 2 — Clean Summary + Addendum (two-phase)

> Static instructions for every fanned-out subagent working on the **"Software Automation and the Knowledge Worker"** survey (`syllabus2.md`). Each agent handles **one** source and works in **two strictly ordered phases**. Read this whole file, then execute Phase 1 fully before Phase 2.

---

## Why two phases (read this first)

This survey is **deliberately prescriptive** about how each source connects to its thesis. We do **not** want that framing to color your summary of the source. So:

- **Phase 1 — CLEAN SUMMARY.** Summarize the source on its own terms, with **no knowledge of the survey, its thesis, or its prescribed connections.** Write it to disk and commit to it.
- **Phase 2 — ADDENDUM.** *Only then* read the survey and append a separate section on how the source relates to it. You may **not** revise the Phase-1 summary afterward.

### 🚧 Firewall rules (do not break)
- During **Phase 1** you must **NOT** open `syllabus2.md`, **NOT** open `sources2.json`, and **NOT** infer or invent a "project angle." Treat the source as if writing a neutral encyclopedia entry.
- Your task gives you only the source's neutral identity (title, authors, year, venue, type). That is all Phase 1 gets.
- Write the summary file at the **end of Phase 1**. The summary text must exist on disk **before** you read anything about the survey.
- In **Phase 2**, append only — never edit the words of the `## Summary`.

---

## PHASE 1 — Clean summary

1. **Research the source (moderate depth).** Run ~2–4 targeted web searches, then **fetch and read at least 1–2 authoritative sources** (the work's abstract/introduction, a scholarly review, the author's own summary, a reputable encyclopedia/journal page). Ground the summary in the work's real content.
2. **Write a neutral, framing-agnostic summary** of ~**150–190 words**: the work's central thesis/argument, the key concept(s) it introduced, its method or evidence, and its place in its own field. Name specific ideas, not vague gestures. Do **not** mention "knowledge work," "automation," "deskilling," etc. **unless those are genuinely the source's own subject** — describe what the work is actually about, in its own terms.
3. **Write the file** at:

   ```
   /Users/avneeshsarwate/aiEconResearch/summaries2/<your-source-slug>.md
   ```

   with this exact structure (Phase-1 frontmatter + summary body):

   ```markdown
   ---
   slug: <your-source-slug>
   title: "<the work's title>"
   authors: "<author(s)>"
   year: <year>
   venue: "<venue>"
   type: "<type>"
   key_concepts: [<3–6 named concepts central to the work>]
   confidence: "<high | medium | low — how well-grounded in verified info>"
   sources_consulted:
     - "<url or title you actually read>"
     - "<...>"
   ---

   ## Summary

   <the ~150–190-word clean, neutral summary>
   ```

   This summary is now **final.**

---

## PHASE 2 — Addendum: relation to the core topic

Only after the file above exists:

1. **Read the survey.** Open `/Users/avneeshsarwate/aiEconResearch/syllabus2.md` — read the top **"Framing"** section (the celebratory-vs-critical dispute and the two analytic axes) and the **Part** your source sits in. Then open your source's entry in `/Users/avneeshsarwate/aiEconResearch/sources2.json` and read its **`syllabus_note`** — this is the curator's *prescribed connection*.
2. **Append an addendum** of ~**90–140 words** that explains how this source relates to the survey's organizing question (software automation of cognitive work; the celebratory↔critical / automate↔informate / substitution↔complementarity axes; the genealogy of the worker category; and the material/geopolitical through-line). **Engage** the curator's prescribed connection — confirm it, sharpen it, or (where the clean reading warrants) push back on it — but do **not** merely restate it. Where the clean summary and the prescribed framing sit in tension, say so; that tension is exactly what this survey is interested in.
3. **Use the `Edit` tool** to (a) append the addendum section and (b) add the Phase-2 frontmatter fields. Do not touch the `## Summary` text.

   Append this section to the body:

   ```markdown

   ## Addendum — Relation to the core topic

   <the ~90–140-word connection, engaging the prescribed note>
   ```

   And add these keys to the YAML frontmatter:

   ```yaml
   syllabus_part: "<the source's syllabus_part>"
   tags: [<rigor tags from sources2.json>]
   lineage: "<celebratory | critical | analytic | empirical>"   # which side of the dispute, or its role
   connection_hook: "<one sentence: this source's single most important relation to the core topic>"
   ```

   - `lineage`: **celebratory** (upgrading/autonomy line — Drucker/Bell/etc.), **critical** (deskilling/dependency line — Mills/Braverman/etc.), **analytic** (a framework/lens that is not partisan — e.g. Abbott, Zuboff, task-based models), or **empirical** (a measurement/field study). Use your judgment from the clean reading + the survey.

---

## What to return

After both phases, return a short status object (the workflow enforces a JSON schema): `slug`, `file_path`, `summary_words`, `addendum_words`, `lineage`, `confidence`. Keep it terse — the substance lives in the file.
