---
title: "Work"
description: "Projects and papers by Ji Won Kim: LLM agents, language model evaluation, on-device audio, sound event detection and speaker diarization."
layout: list
---

# Work

## Agents

### [Personalized agent](personalized-agent.md)
^ 2026 to now, in development
^ No public source
^ !figure thumbs/product-assistant

An AI agent that adapts to each customer. It is separate from the shopping assistant. I built its runtime, its tool integration over MCP, and a trace-based evaluation framework for multi-turn tasks.

### [Shopping assistant](shopping-assistant.md)
^ 2025 to 2026
^ No public source
^ !figure thumbs/chatbot

A multi-agent assistant on samsung.com, launched in March 2026. I built orchestrator features, product answers grounded in search results, and a proof of concept of its evaluation pipeline, and led the system prompt engineering.

## Evaluation

### [TRUEBench](truebench.md)
^ 2024 to 2025
^ [Paper](https://aclanthology.org/2025.findings-emnlp.776/), [leaderboard](https://huggingface.co/spaces/SamsungResearch/TRUEBench)
^ !figure thumbs/truebench

A multilingual, multi-turn benchmark for language model assistants, in Findings of EMNLP 2025. I built parts of the dataset by hand, ran the GPQA-Diamond experiments, and made parts of its page on Hugging Face. Co-author.

### [Judge model](rl-judge-model.md)
^ 2024 to 2025
^ No public source
^ !figure thumbs/judge

A grader for Korean answers. I extended its data, trained it with GRPO from an open language model, and compared its scores with human ratings.

## Audio

### [On-device audio classification for CCTV](cctv-ondevice-audio-classification.md)
^ 2023 to 2024
^ No public source
^ !figure thumbs/cctv

Real-time abnormal sound detection on the camera itself, at about 30&nbsp;ms per inference, deployed to production CCTV hardware. I led the team, from curating audio data and distilling a small model to porting it to C++.

### [DCASE 2023, sound event detection](dcase-2023-sed.md)
^ 2023
^ [Official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results), [report](https://arxiv.org/abs/2306.06461), [workshop paper](https://dcase.community/documents/workshop2023/proceedings/DCASE2023Workshop_Kim_34.pdf)
^ !figure thumbs/dcase2023

First place in the challenge without ensembling, second place with it, and the Judges' Award. A semi-supervised system trained on labels it made and filtered itself. First author.

### [VoxSRC 2023, speaker diarization](voxsrc-2023-diarization.md)
^ 2023
^ [Paper](https://arxiv.org/abs/2308.07788)
^ !figure thumbs/voxsrc2023

Fourth place in Track 4 of the challenge, by combining two kinds of speaker embedding, ResNet293 and MFA-Conformer. Co-author.

### [DCASE 2022, sound event detection](dcase-2022-sed.md)
^ 2022
^ [Official results](https://dcase.community/challenge2022/task-sound-event-detection-in-domestic-environments-results), [report](https://dcase.community/documents/challenge2022/technical_reports/DCASE2022_Kim_103_t4.pdf)
^ !figure thumbs/dcase2022

Joint fourth place in the challenge, and joint second among systems without external resources, using selective kernels across frequency and channel (FCSK). First author.

### [VoxSRC 2022, speaker diarization](voxsrc-2022-diarization.md)
^ 2022
^ [Paper](https://arxiv.org/abs/2209.10357)
^ !figure thumbs/voxsrc2022

Third place in Track 4 of the challenge, open diarization, with the GIST-AiTeR team. Co-author.

## Conference papers

### [Sound Event Detection Using EfficientNet-B2 with an Attentional Pyramid Network](sed-icce-2023-efficientnet.md) {.paper}
^ 2023
^ [IEEE Xplore](https://ieeexplore.ieee.org/document/10043590/)
^ !figure thumbs/pyramid-attention

**Ji Won Kim**, Geon Woo Lee, Chang-Soo Park, Hong Kook Kim. IEEE International Conference on Consumer Electronics (ICCE).

### [Sound Event Detection Using Attention and Aggregation-Based Feature Pyramid Network](sed-apcc-2022-fpn.md) {.paper}
^ 2022
^ [IEEE Xplore](https://ieeexplore.ieee.org/document/9943734/)
^ !figure thumbs/pyramid

**Ji Won Kim**, Geon Woo Lee, Hong Kook Kim, Nam Kyun Kim. Asia-Pacific Conference on Communications (APCC).

### [Automatic Generation of Emotional Comments on News-Articles using Sequence-to-Sequence Model](emotional-comments-s2s-2017.md) {.paper}
^ 2017
^ [Paper, in Korean](https://koreascience.kr/article/CFKO201712470015356.page)
^ !figure thumbs/comments

Chun-Young Park, Yo-Han Park, Hye-Ji Jeong, **Ji Won Kim**, Yong-Seok Choi, Kong Joo Lee. Annual Conference on Human and Language Technology (HCLT).
