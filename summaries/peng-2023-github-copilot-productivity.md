---
slug: peng-2023-github-copilot-productivity
title: "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot"
authors: "Sida Peng, Eirini Kalliamvakou, Peter Cihon & Mert Demirer"
year: 2023
syllabus_part: "VI.b — Field and lab experiments on generative AI"
tags: [empirical]
key_concepts: ["randomized controlled trial", "AI pair programming", "task-completion speed", "skill-biased heterogeneity", "complementarity vs. substitution"]
relevance_hook: "A clean causal estimate that a narrow code-completion tool roughly doubles task speed, with larger gains for less-experienced workers—evidence the second-order effect may be skill compression, not just acceleration."
material_or_geopolitical: "neither/other"
confidence: "high"
sources_consulted:
  - "https://arxiv.org/abs/2302.06590"
  - "https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/"
---

In a controlled randomized experiment (authored by Microsoft/GitHub researchers), recruited developers were asked to implement an HTTP server in JavaScript as quickly as possible; the treatment group with access to GitHub Copilot completed the task 55.8% faster than the control group—the "roughly twice as fast" figure the syllabus cites. The contribution is one of the cleanest pieces of causal, task-level evidence that an LLM-based coding assistant materially raises measured output speed on a bounded software task, and it is a foundational data point for the field-experiment cluster (read with Brynjolfsson–Li–Raymond, Noy–Zhang, and Dell'Acqua's "jagged frontier"). For the project's question, the study's most useful element is less the headline number than its heterogeneity: the authors flag larger gains for less-experienced developers and suggest AI could ease entry into software careers—the same skill-compression pattern seen elsewhere, where a narrow capability diffuses tacit expertise downward and reshapes the labor market rather than merely speeding incumbents. The caveats matter: a single, well-specified greenfield task with strong external-validity limits, measuring speed (not quality, maintenance, or the over-trust failures the jagged-frontier work surfaces). It is best read as evidence of within-task complementarity—the micro-foundation whose aggregate and distributional consequences remain genuinely contested.
