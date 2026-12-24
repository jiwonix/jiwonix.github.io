---
title: "Personalized agent"
description: "An AI agent that adapts to each customer, in development. Ji Won Kim built its runtime, MCP tools and trace-based evaluation."
---

# Personalized agent
^ Samsung Electronics, 2026 to now
^ In development
^ Agent runtime, tools and evaluation
^ Separate from the [shopping assistant](shopping-assistant.md)

Our team is building an AI agent that adapts to each customer. It is in development, so this page is about the engineering, not the product.[^internal]

[^internal]: No public source. Described in general terms, without the company's code, data or numbers. See [my work at Samsung Electronics](../experience/samsung-electronics-ax.md).

My main contributions so far are to the LLM agent's runtime, its tool integration, and the evaluation of multi-turn agent workflows.

## Agent runtime

An agent answers by calling tools, such as search. While it does, the person waits.

I implemented concurrent tool execution and response streaming to reduce that wait. Tool calls that don't depend on each other run at the same time, and the answer can be read as it is written. Before it starts, progress updates make the ongoing work visible.

!figure runtime-timeline
One request with three tool calls, and what each change does to the wait. A hatched answer can be read only when it is complete, a solid one as it is written. An illustration, not measurements.

I also built the controls for calls that go wrong: time limits on calls to external services, cancellation handling, and recovery from interrupted requests. Particular calls and kinds of failure have a fallback, so the agent can continue with the information it has. Not every failure can be recovered from.

## Tool integration with MCP

I built tool servers for the agent to call. I then migrated the existing integrations between the agent and its tools to the Model Context Protocol (MCP), an open standard for how an agent discovers tools and calls them.

The migration covered both sides: tool contracts defined for MCP, MCP support in the tool server, an MCP client in the agent, and the existing call paths moved over. I validated it with end-to-end interoperability tests, in which a standard MCP client discovers the tools and calls them.

## Trace-based evaluation

A conversation can sound helpful and still end before the user reaches their goal.

I built a trace-based evaluation framework for multi-turn agents. A trace is the record of a run: the actions that were observed, their results, and what the person was shown. The evaluator reads recorded conversations and decides whether each task reached its intended outcome.

What counts as success is kept apart from the recordings. Each scenario has a task definition: where the task starts, what it must include, and what counts as reaching the goal. Because of that split, evaluation runs offline. When a rule changes, a batch of saved sessions is checked again without calling the model again.

!figure product-assistant-evaluation
How a recorded session is checked, simplified. Green marks where I worked.

An incomplete record is not a failed task. I kept sessions with too little recorded separate from sessions where the evidence showed that a step never happened, so missing evidence would not count against the agent.

## Observability

Evaluation tells us whether the task was done, not what it cost or how long the person waited. I instrumented the agent's workflows to record model calls, token use, inference cost and latency, and the evaluation report adds them up for each run.

For latency, I measured time to first token, time to first output and time to the first text of the answer as three separate numbers. A progress update arrives early, and it is not the answer.

For cost, I kept unknown apart from zero. Incomplete usage or pricing data makes a cost unknown, not free, so totals are not understated. A call that never ran is a different case again.

## Stack

LLM agents, concurrent tool calling, response streaming, the Model Context Protocol (MCP), retrieval-augmented generation (RAG), semantic search, vision-language models, trace-based and offline evaluation of task completion, latency instrumentation, token and cost accounting.
