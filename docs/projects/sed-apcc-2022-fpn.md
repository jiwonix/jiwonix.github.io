---
title: "Feature pyramids for sound events"
description: "Sound Event Detection Using Attention and Aggregation-Based Feature Pyramid Network, APCC 2022, first author Ji Won Kim."
---

# Feature pyramids for sound events
^ APCC, 2022
^ First author

"Sound Event Detection Using Attention and Aggregation-Based Feature Pyramid Network", published at the Asia-Pacific Conference on Communications (APCC), 2022.[^paper] By **Ji Won Kim**, Geon Woo Lee, Hong Kook Kim and Nam Kyun Kim.

[^paper]: [IEEE Xplore](https://ieeexplore.ieee.org/document/9943734/).

## The idea

Some sounds are over in a moment and others last the whole recording. A feature pyramid network (FPN) looks at the audio at several resolutions at once, so it can pick up both.

!figure feature-pyramid
Two sounds at three resolutions. An illustration.

The paper adds attention and aggregation to the pyramid and builds them into the backbone of a sound event detector, to represent sounds better across those scales. Our [ICCE paper](sed-icce-2023-efficientnet.md) the next year also used a pyramid, on an EfficientNet-B2 backbone.

## Stack

Sound event detection, feature pyramid networks, attention, deep learning for audio.
