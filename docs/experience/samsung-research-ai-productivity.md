---
title: "Samsung Research"
description: "Ji Won Kim's work on the AI Productivity Team at Samsung Research: the TRUEBench benchmark, a judge model, and Korean evaluation data."
---

# Samsung Research
^ October 2024 to November 2025
^ AI Software Engineer, AI Productivity Team
^ Seoul, Korea

I worked on evaluating large language models: the infrastructure for measuring their quality, and research on reward models and automatic judging for Korean.

## TRUEBench

- Built parts of the [TRUEBench](../projects/truebench.md) dataset by hand.[^truebench]
- Co-authored the paper, and ran experiments for it, including GPQA-Diamond.
- Built and released parts of the benchmark's page on Hugging Face, where anyone can check the results, including those for Korean.

^ !figure thumbs/truebench [TRUEBench](../projects/truebench.md), Findings of EMNLP 2025

[^truebench]: Findings of EMNLP 2025. [Paper](https://aclanthology.org/2025.findings-emnlp.776/), [leaderboard](https://huggingface.co/spaces/SamsungResearch/TRUEBench).

## A judge model

- Extended Korean datasets derived from RewardBench, and trained our [judge model](../projects/rl-judge-model.md) with GRPO, starting from an open language model.[^judge]
- Ran correlation experiments between human ratings and the judge's scores, to show how well the two agree.
- Extended the coverage of our automated evaluation.

^ !figure thumbs/judge [Judge model](../projects/rl-judge-model.md)

[^judge]: No public source. Described in general terms, without the company's code, data or numbers.
