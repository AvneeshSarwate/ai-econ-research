---
slug: shumailov-2024-model-collapse
title: "AI Models Collapse When Trained on Recursively Generated Data"
authors: "Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao, Nicolas Papernot, Ross Anderson, Yarin Gal"
year: 2024
venue: "Nature"
type: "article"
key_concepts: [model collapse, recursively generated data, statistical approximation error, functional expressivity error, functional approximation error, loss of distribution tails]
confidence: "high"
syllabus_part: "V — The new deskilling worry"
tags: [empirical]
lineage: "empirical"
connection_hook: "The supply-side mechanism behind 'epistemic monoculture': models retrained on their own output lose distributional tails and homogenize, mirroring the demand-side narrowing of human attention."
sources_consulted:
  - "https://www.nature.com/articles/s41586-024-07566-y"
  - "https://www.pure.ed.ac.uk/ws/portalfiles/portal/460496122/ShumailovEtalNature2024AIModelsCollapseWhen.pdf"
  - "https://www.ibm.com/think/topics/model-collapse"
---

## Summary

This paper identifies and formalizes "model collapse," a degenerative process in which generative models trained on data produced by earlier generations of models progressively forget the true underlying data distribution. Using mathematical analysis alongside experiments on Gaussian mixture models, variational autoencoders, and a language model (OPT-125m fine-tuned recursively), the authors show that when each generation learns from the synthetic output of its predecessor, performance degrades systematically across generations even as training data grows. They distinguish early collapse—the loss of low-probability events in the distribution's tails—from late collapse, where outputs converge to a narrow, low-variance approximation bearing little resemblance to the original. The effect is attributed to three compounding error sources: statistical approximation error from finite sampling, functional expressivity error from limited model capacity, and functional approximation error from imperfect optimization. The authors argue the defects are effectively irreversible and warn that as AI-generated content proliferates online, indiscriminate web-scraped training risks polluting future models, raising the value of genuinely human-produced data and provenance tracking.

## Addendum — Relation to the core topic

The curator casts this as the supply-side mirror of Peterson's demand-side "knowledge collapse," and the pairing holds: where Peterson narrows the human attention distribution, Shumailov narrows the machine's, both shedding tails. Worth sharpening, though, that this is the most purely technical entry in Part V—it studies model degradation, not knowledge workers, and offers no direct deskilling claim. Its survey value is precisely as the mechanism beneath the metaphor: it shows the "monoculture" worry is grounded in a demonstrated statistical process, not just rhetoric. One tension worth flagging: model collapse depends on indiscriminate recursive retraining, and curated human data breaks the loop—so the result also implies that human judgment remains structurally indispensable, complementing rather than only menacing the worker.
