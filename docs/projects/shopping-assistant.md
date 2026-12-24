---
title: "Shopping assistant"
description: "A multi-agent assistant on samsung.com, launched in March 2026. Ji Won Kim built orchestrator features, retrieval and evaluation, and led prompt engineering."
---

# Shopping assistant
^ Samsung Electronics, 2025 to 2026
^ Orchestrator, retrieval, evaluation
^ Led system prompt engineering

A multi-agent assistant on samsung.com, launched in March 2026 with my work in production.[^internal]

Our team built it around an orchestrator, which passes each question to the right agent.

[^internal]: No public source for my part in it. Described in general terms, without the company's code, data or numbers. This is [my work at Samsung Electronics](../experience/samsung-electronics-ax.md).

!figure chatbot-flow
How a question becomes an answer, simplified. Green marks where I worked.

## Orchestration and prompts

I built features and safety measures in the orchestrator, and applied framework updates to the multi-agent system.

I also led the system prompt engineering, designing and tuning prompts so that each question reaches the right agent and the answers stay consistent. That included tuning them for messages with two intents.

## Answers from search

I built the product answers that are grounded in search results.

A reranker puts what the search returns in order. I trained alternatives to using a large language model (LLM) as the reranker, including an open reranker model and encoder-based models. I used the LLM reranker's output as pseudo-labels: its results stood in for labels made by people.

I measured two things: how often the trained models gave the same result as the LLM reranker, and how much response time they saved.

## Speed and load

I wrote trace analysis tools that measure response latency and token use.

I ran load tests on single components and on the full system, under several traffic profiles. I also analyzed logs from user tests to diagnose orchestration issues.

## Evaluation

I built a proof of concept of the end-to-end evaluation pipeline. I defined the metrics and scenario-based test cases, built the pipeline that runs them from start to finish, and made a Streamlit dashboard for reviewing the results.

!figure chatbot-evaluation
The evaluation loop, from test case to better prompt. Green marks where I worked.

Other engineers built the production version. I reviewed test cases with the dedicated evaluators and used their feedback to tune the prompts.

## What was hard

- Balancing answer quality and latency when several agents work together. Model calls in a row add up, and a faster reranker is only worth it if its answers stay right.
- Keeping behavior consistent across a conversation of many turns.
- Covering more behavior with tests without making them too costly to maintain.
- Turning what users expect from a good answer into criteria a test can repeat.

## Stack

Python, Streamlit, multi-agent orchestration, system prompt engineering, retrieval, reranker training with pseudo-labels, LLM evaluation, load testing, trace analysis.
