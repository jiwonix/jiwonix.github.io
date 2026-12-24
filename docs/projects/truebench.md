---
title: "TRUEBench"
description: "TRUEBench, in Findings of EMNLP 2025: a multilingual, multi-turn benchmark for language model assistants, and Ji Won Kim's part in it."
---

# TRUEBench
^ Samsung Research, 2024 to 2025
^ Co-author

A public benchmark for language models used as work assistants, published in Findings of EMNLP 2025.[^paper] At [Samsung Research](../experience/samsung-research-ai-productivity.md) I built parts of the dataset, ran experiments for the paper, and built parts of its public page.

[^paper]: “TRUEBench: Can LLM Response Meet Real-world Constraints as Productivity Assistant?” By Jiho Park, Jongyoon Song, Minjin Choi, Kyuho Heo, Taehun Huh and **Ji Won Kim**. [Paper](https://aclanthology.org/2025.findings-emnlp.776/), [preprint](https://arxiv.org/abs/2509.22715), [leaderboard](https://huggingface.co/spaces/SamsungResearch/TRUEBench).

## What it tests

TRUEBench checks whether a model meets every constraint in a request. It looks for two failures in particular: missing the constraints nobody spelled out, and losing track of them over a long conversation.

- It covers 12 languages, and instructions that mix languages in one prompt.
- It scores both explicit and implicit constraints.
- In its multi-turn scenarios, constraints build up from one turn to the next.

The version in the paper has 1,329 requests. A language model acts as the judge of each answer, and the paper reports results for 31 models.[^size]

[^size]: Sections 1 and 3 of the [preprint](https://arxiv.org/abs/2509.22715).

!figure truebench-checklist
How one answer is scored. The request comes from the paper, and the results are made up to show the rule.[^example]

[^example]: Shortened from Figure 2 of the [paper](https://aclanthology.org/2025.findings-emnlp.776/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

It is hard on purpose. OpenAI o1 has an overall pass rate of 69.07%.[^o1]

[^o1]: Reported in the [preprint](https://arxiv.org/abs/2509.22715).

!figure truebench-categories
Where OpenAI o1 passes and where it fails[^categories]

[^categories]: Table 5 of the [preprint](https://arxiv.org/abs/2509.22715).

## My part

I built parts of the dataset by hand, to raise its realism and quality. I ran experiments for the paper, including GPQA-Diamond, a set of graduate-level science questions. I also built parts of the benchmark's page on Hugging Face and of the process that publishes results there.

!figure truebench-leaderboard
The leaderboard on December 23, 2026[^live]

[^live]: The ranking changes as models are added. [See it now](https://huggingface.co/spaces/SamsungResearch/TRUEBench).

## Trade-offs

A harder benchmark is closer to real use, but it lowers every pass rate. Automatic verifiers let you check more answers, but they still need careful calibration against human judgment. I also trained a [judge model](rl-judge-model.md) and compared its scores with human ratings.

## Stack

LLM evaluation, multilingual benchmark design, constraint verification, benchmark experiments, dataset and leaderboard publication.
