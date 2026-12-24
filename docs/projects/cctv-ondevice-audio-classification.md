---
title: "On-device audio classification for CCTV"
description: "Real-time abnormal sound detection that runs on a security camera, with about 30 ms inference latency. Ji Won Kim led the team from data curation to C++."
---

# On-device audio classification for CCTV
^ [GIST](../experience/index.md), 2023 to 2024
^ Team lead

A system that runs on the security camera itself and detects abnormal sounds in real time, with an inference latency of about 30 milliseconds. It was deployed to production CCTV hardware. I led the team through data curation, model optimization, the port to C++ and validation.[^none]

[^none]: No public source. It was an industrial project.

!figure cctv-flow
Every step runs on the camera, in C++. Green marks what my team built.

## Data

We curated recordings to cover abnormal sounds and background noise, and used augmentation to make the model more robust.

## A model small enough

A camera has little computing power to spare. We used knowledge distillation, where a small model learns from a larger one, to get a lightweight model that fits on the device.

## In C++

We ported the whole path to a C++ runtime: preprocessing the sound, running the model, and postprocessing its output.

## Validation

We measured latency and quality in internal QA and in field tests. It performed well in both, and then went into production.

## Stack

Edge AI, audio classification, knowledge distillation, C++ signal processing, real-time optimization.
