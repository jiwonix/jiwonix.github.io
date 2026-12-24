---
title: "Resume"
description: "Resume of Ji Won Kim, AI Software Engineer: agents at Samsung Electronics, language model evaluation at Samsung Research, and award-winning audio research."
layout: resume
---

# Ji Won Kim
^ <button type="button" onclick="print()">Save as PDF</button>

AI Software Engineer

[top9076p@gmail.com](mailto:top9076p@gmail.com), [github.com/jiwonix](https://github.com/jiwonix), [LinkedIn](https://www.linkedin.com/in/jiwon-kim-04839b229/), [Google Scholar](https://scholar.google.co.kr/citations?user=gioqkC8AAAAJ)

I build LLM agents, and the tests that show whether they work.

## Experience

### Samsung Electronics
^ Dec 2025 to now

AI Software Engineer, AX Dev Team

- For a [personalized agent](projects/personalized-agent.md), in development, built parallel tool calls, streamed progress updates, and time limits with fallbacks for some failed or interrupted calls. Migrated its tools to the Model Context Protocol (MCP) and tested them with a standard client.
- Built its offline evaluator, which checks recorded conversations for whether each task reached its goal, and reports latency, token use and cost.
- For a separate multi-agent shopping assistant, launched in March 2026, built orchestrator features, safety measures and retrieval, and led the system prompt engineering.
- Prototyped its evaluation pipeline and ran load tests before launch.
- Built tools that trace its latency and token use. Trained open and encoder-based rerankers, with an LLM reranker's output as pseudo-labels.

### Samsung Research
^ Oct 2024 to Nov 2025

AI Software Engineer, AI Productivity Team

- Co-author of [TRUEBench](https://aclanthology.org/2025.findings-emnlp.776/) (Findings of EMNLP 2025), an AI assistant benchmark of 1,329 requests in 12 languages. Built parts of it by hand and ran experiments.
- Extended Korean datasets derived from RewardBench, trained a judge model with GRPO, and compared it with human ratings. It cut manual review in repeated checks.

## Audio research

### Sound event detection
^ 2022 to 2023

First of 15 teams without ensembling at [DCASE 2023](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results), with a timing score of 0.591 against the stronger baseline's 0.510, and the Judges' Award. Joint fourth in 2022. First-author papers at the [DCASE 2023 Workshop](https://dcase.community/documents/workshop2023/proceedings/DCASE2023Workshop_Kim_34.pdf), [ICCE 2023](https://ieeexplore.ieee.org/document/10043590/) and [APCC 2022](https://ieeexplore.ieee.org/document/9943734/).

### Abnormal sound detection on security cameras
^ 2023 to 2024

Led the team, from data curation through knowledge distillation to the C++ port. Runs on production camera hardware, at about 30&nbsp;ms per inference.

### Speaker diarization
^ 2022 to 2023

Third at [VoxSRC 2022](https://arxiv.org/abs/2209.10357) (5.12% error), fourth at [VoxSRC 2023](https://arxiv.org/abs/2308.07788) (4.88%). Co-author.

## Education

### Gwangju Institute of Science and Technology (GIST)
^ Jan 2022 to Feb 2024

M.S. in Artificial Intelligence, GPA 3.75 out of 4.5

### Chungnam National University
^ Mar 2016 to Feb 2022

B.S. in Information and Communications Engineering, GPA 4.26 out of 4.5, second of 70. National Science and Technology Scholarship, full tuition, 2020.

## Skills

Python, C++, SQL, PyTorch, Hugging Face<br>
Korean (first language), English (working language)
