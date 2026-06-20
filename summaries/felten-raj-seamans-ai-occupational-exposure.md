---
slug: felten-raj-seamans-ai-occupational-exposure
title: "AI Occupational Exposure (AIOE) work"
authors: "Edward Felten, Manav Raj & Robert Seamans"
year: 2021
syllabus_part: "VI.a — The Contemporary AI Debate: Exposure and labor-market empirics"
tags: [empirical]
key_concepts: ["AI Occupational Exposure (AIOE)", "task/ability-based exposure measure", "AI application–ability relatedness matrix", "industry and geographic exposure (AIIE, AIGE)", "exposure vs. displacement", "skill-biased AI"]
relevance_hook: "A reproducible, mechanism-grounded map of which occupations, industries, and places a narrow set of AI capabilities reaches first — the empirical substrate for tracing who is positioned to gain or bear costs."
material_or_geopolitical: "neither/other"
confidence: "high"
sources_consulted:
  - "https://sms.onlinelibrary.wiley.com/doi/full/10.1002/smj.3286 (Felten, Raj, Seamans, SMJ 2021)"
  - "https://www.aeaweb.org/articles?id=10.1257/pandp.20181021 (Felten, Raj, Seamans, AEA P&P 2018)"
  - "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3368605 (The Occupational Impact of AI: Labor, Skills, and Polarization, 2019)"
  - "https://github.com/AIOE-Data/AIOE"
---

Across a connected series (AEA P&P 2018; "Labor, Skills, and Polarization" 2019; Strategic Management Journal 2021; a generative-AI extension 2023), Felten, Raj, and Seamans built and validated the AI Occupational Exposure (AIOE) measure. Their method is deliberately mechanistic: they link a small set of concrete AI applications (image recognition, language modeling, strategic-game play, translation) to 52 O*NET workplace abilities via a relatedness matrix — crowdsourced from Mechanical Turk and benchmarked against EFF AI-progress data — then aggregate ability-level exposure to occupations weighted by each ability's prevalence and importance. Aggregating further yields industry (AIIE) and county-level geographic (AIGE) exposure, all released as a public dataset. Their core empirical findings: AI exposure skews toward higher-wage, higher-skill, software-intensive occupations (unlike prior routine-biased automation), is associated with small positive wage effects and roughly flat employment, and is geographically concentrated.

For the project's question, AIOE supplies the disciplined operationalization of "reach": it converts a narrow bundle of capabilities into a measurable map of which tasks, occupations, and places are first touched. Critically, the authors stress exposure is *not* displacement — overlap with AI capabilities, not a forecast of job loss — making the measure a substrate for analyzing reorganization and distribution rather than a verdict on it.
