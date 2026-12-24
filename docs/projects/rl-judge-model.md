---
title: "Judge model"
description: "A judge model trained with GRPO to grade answers in Korean, and compared with human ratings, by Ji Won Kim."
---

# Judge model
^ Samsung Research, 2024 to 2025
^ Data, training and validation

A model that grades the answers of other language models, trained with reinforcement learning. I extended the data, trained the model, and measured how well it agrees with people.[^internal]

[^internal]: No public source. Described in general terms, without the company's code, data or numbers. This was part of [my work at Samsung Research](../experience/samsung-research-ai-productivity.md), where I also worked on [TRUEBench](truebench.md).

!figure judge-flow
From Korean data to a judge that is checked against people. Green marks where I worked.

## Data and training

I extended Korean datasets derived from RewardBench, a benchmark for reward models, to cover more types of task. On those I trained the judge, starting from an open language model. I used GRPO (group relative policy optimization), a reinforcement learning method, so that its judging takes preferences into account.

## Checking it against people

I ran correlation studies between human ratings and the judge's scores. I also compared it with a baseline judge, and tested how it holds up across prompt styles and subject areas. I leave the results out here.

## In use

We added the judge's scores to our evaluation workflows. That made routine evaluation more consistent, and cut the manual review in repeated quality checks.

## Stack

LLM evaluation, reward modeling and judge models, reinforcement learning (GRPO), open language models, Korean evaluation datasets.
