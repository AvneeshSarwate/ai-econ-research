---
slug: peng-2023-github-copilot-s2
title: "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot"
authors: "Sida Peng, Eirini Kalliamvakou, Peter Cihon, Mert Demirer"
year: 2023
venue: "Working paper (Microsoft / GitHub); arXiv:2302.06590"
type: "working-paper"
key_concepts: ["AI pair programmer", "controlled productivity experiment", "task completion speed", "heterogeneous treatment effects", "developer onboarding", "generative AI code completion"]
confidence: "high"
sources_consulted:
  - "https://arxiv.org/abs/2302.06590"
  - "https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/"
syllabus_part: "V — What the field/lab evidence shows"
tags: [empirical]
lineage: "empirical"
connection_hook: "A controlled experiment quantifying generative AI complementing a high-skill cognitive task (software development), with gains skewed toward less-experienced workers."
---

## Summary

This working paper reports a controlled experiment measuring how an AI code-completion assistant, GitHub Copilot, affects programmer productivity. The authors recruited professional software developers and randomly assigned them to a treatment group with Copilot access or a control group without it. Each participant was asked to implement an HTTP server in JavaScript as quickly as possible, allowing the study to compare completion times across conditions. The headline result is that developers using Copilot completed the task 55.8% faster than the control group, a large and statistically significant speedup, while task-completion rates themselves were not meaningfully affected. The paper also examines heterogeneity, finding that the productivity benefit was larger for less experienced developers, those facing higher workloads, and older developers. The authors interpret these patterns as evidence that AI pair programmers may ease entry into software development careers. The study's main contribution is rigorous experimental quantification of generative-AI assistance for coding, though its narrow single-task, lab-based design limits direct generalization to complex real-world software work.

## Addendum — Relation to the core topic

The curator reads this as concrete field evidence of AI complementing a high-skill cognitive task (~2x coding speed). The clean reading mostly confirms this, but with caveats the survey's framing should sharpen. First, the 55.8% headline comes from a single artificial lab task (an HTTP server), not field work, so "complementation" is measured narrowly. Second, the heterogeneity finding—larger gains for less-experienced developers—maps directly onto the survey's substitution/complementarity and deskilling/upgrading axes, echoing Brynjolfsson-Li-Raymond's skill-compression result. That same pattern is double-edged: it can read as upgrading (lowering entry barriers) or, in Braverman's key, as routinizing the codifiable core of programming. Notably, the study measures speed, not the cognition-erosion worry that Lee et al. (2025) later raises—an absence the survey's Part V tension exploits.
