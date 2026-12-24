---
title: "EfficientNet for sound events"
description: "Sound Event Detection Using EfficientNet-B2 with an Attentional Pyramid Network, ICCE 2023, first author Ji Won Kim."
---

# EfficientNet for sound events
^ ICCE, 2023
^ First author

"Sound Event Detection Using EfficientNet-B2 with an Attentional Pyramid Network", published at the IEEE International Conference on Consumer Electronics (ICCE), 2023.[^paper] By **Ji Won Kim**, Geon Woo Lee, Chang-Soo Park and Hong Kook Kim.

[^paper]: [IEEE Xplore](https://ieeexplore.ieee.org/document/10043590/).

## The idea

Consumer devices have limited computing power. The paper takes EfficientNet-B2, a network designed to be efficient, as the backbone, and adds an attention-based pyramid that extracts features at several scales.

!figure efficientnet-flow
Where the pyramid sits

The aim is a balance: a model efficient enough for practical use that still represents both short and long sounds. Our [APCC paper](sed-apcc-2022-fpn.md) from 2022 also used a feature pyramid.

## Stack

Sound event detection, EfficientNet-B2, attentional pyramids, audio feature learning.
