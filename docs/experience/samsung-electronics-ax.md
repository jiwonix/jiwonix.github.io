---
title: "Samsung Electronics"
description: "Ji Won Kim's work in the AX Dev Team at Samsung Electronics: a launched shopping assistant and a separate, personalized AI agent."
---

# Samsung Electronics
^ December 2025 to now
^ AI Software Engineer, AX Dev Team
^ Seoul, Korea

I have worked on two separate projects in the AX Dev Team. The newer one is a personalized AI agent, started in 2026. The other is a shopping assistant that has launched.[^internal]

[^internal]: No public source. Described in general terms, without the company's code, data or numbers.

## The personalized agent
^ 2026 to now
^ In development

I work on a [personalized agent](../projects/personalized-agent.md), which adapts to each customer. It is in development. Most of my work is on the agent itself: its runtime, its tools and its evaluation.

- Built streaming responses and progress updates, concurrent tool calls, and time limits with fallbacks for calls to external services.
- Built tool servers, migrated existing tool integrations to the Model Context Protocol (MCP), and tested them end to end with a standard MCP client.
- Built a trace-based evaluation framework that checks recorded multi-turn conversations for task completion, offline and without new model calls.
- Instrumented model calls for latency, token use and cost, with time to first token, time to first output and time to the first text of the answer measured separately.

^ !figure thumbs/product-assistant [Personalized agent](../projects/personalized-agent.md)

## The shopping assistant
^ 2025 to 2026

Our [multi-agent assistant](../projects/shopping-assistant.md) launched on samsung.com in March 2026.

- Built core features of the orchestrator, including safety measures.
- Led system prompt engineering for routing quality and consistent answers.
- Built product answers based on retrieval.
- Trained rerankers with an LLM reranker's output as pseudo-labels, and measured how often they agreed with it and how much response time they saved.
- Built a proof of concept of the end-to-end evaluation pipeline and its review dashboard. Other engineers built the production version.
- Applied framework updates to the multi-agent system and kept its integration points stable.

^ !figure thumbs/chatbot [Shopping assistant](../projects/shopping-assistant.md), launched

## Getting the shopping assistant ready to launch

- Checked the system through end-to-end evaluation and load tests of its components, and extended evaluation coverage before deployment.
- Worked with the dedicated evaluators, reviewed their test cases, and used the findings to tune the prompts.
- Collected and analyzed logs from user tests to diagnose orchestration problems.
- Wrote trace-based tools for analyzing latency and token use.
