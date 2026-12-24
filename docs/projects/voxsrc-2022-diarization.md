---
title: "VoxSRC 2022"
description: "Third place in speaker diarization at VoxSRC 2022, with an error rate of 5.12%, using multi-scale speaker embeddings. Ji Won Kim was a co-author."
---

# VoxSRC 2022
^ [GIST](../experience/index.md), 2022
^ Co-author

Speaker diarization means working out who spoke when. In the 2022 VoxCeleb Speaker Recognition Challenge (VoxSRC), our team, GIST-AiTeR, came third in Track 4, open speaker diarization, with a diarization error rate (DER) of 5.12% on the test set.[^paper]

[^paper]: By Dongkeon Park, Yechan Yu, Kyeong Wan Park, **Ji Won Kim** and Hong Kook Kim. [Paper](https://arxiv.org/abs/2209.10357), [news story in 인공지능신문, in Korean](https://www.aitimes.kr/news/articleView.html?idxno=26101).

!figure voxsrc2022-team
From left, Ji Won Kim, Yechan Yu, Dongkeon Park and Kyeong Wan Park[^team]

[^team]: Photo: GIST, via [인공지능신문](https://www.aitimes.kr/news/articleView.html?idxno=26101).

!figure who-spoke-when
The answer a system has to give. Hatching marks people talking over each other. An example, not a real recording.

We presented the system at the VoxSRC workshop in September 2022.[^talk]

[^talk]: Our [slides](https://mm.kaist.ac.kr/datasets/voxceleb/voxsrc/data_workshop_2022/slides/gist_slides.pdf) and [talk](https://mm.kaist.ac.kr/datasets/voxceleb/voxsrc/interspeech2022.html#aiter_talk).

## Cleaning up the sound

We used FullSubNet, a speech enhancement model that joins a full-band and a sub-band view of the audio. One of our four systems ran on the enhanced sound and the other three on the original. Some recordings came out better with it, so the mix helped.

## Finding speech, and overlapping speech

For voice activity detection (VAD) we compared ResNet+LSTM, SincNet+LSTM, and the two combined. The combination was the most accurate at finding speech. SincNet+LSTM alone gave the lowest error in the full system, so that is the one we used.

For overlapped speech we did the opposite, and averaged the frame-by-frame predictions of both kinds of model. That gave the highest precision.

## Telling voices apart

An MFA-Conformer, trained on VoxCeleb 1 and 2 with SpecAugment, turned each stretch of speech into a speaker embedding. We extracted embeddings from segments of one, two and three seconds, to catch both short bursts of speech and longer, steadier stretches.

## Grouping them

We reduced the embeddings to 128 dimensions with linear discriminant analysis (LDA) and compared them with probabilistic LDA (PLDA).

Agglomerative hierarchical clustering (AHC) made the first groups, with a threshold set for each recording by a two-component Gaussian mixture model. A variational Bayesian HMM (VB-HMM) then refined the boundaries between speakers and settled how many there were.

!figure voxsrc2022-talk
Dongkeon Park presenting this step at Interspeech 2022[^talkphoto]

[^talkphoto]: Photo: GIST, via [인공지능신문](https://www.aitimes.kr/news/articleView.html?idxno=26101).

The entry merged all four systems with DOVER-Lap.

!figure voxsrc2022-errors
The merged system beat each one alone. Lower is better.[^merged]

[^merged]: Table 3 of the [paper](https://arxiv.org/abs/2209.10357).

[The next year's system](voxsrc-2023-diarization.md) built on this one.

## Stack

Speaker diarization, speech enhancement, voice activity detection, multi-scale embeddings, PLDA clustering, overlapped speech detection.
