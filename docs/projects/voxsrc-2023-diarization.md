---
title: "VoxSRC 2023"
description: "Fourth place in speaker diarization at VoxSRC 2023, with a 4.88% error rate, by combining ResNet293 and MFA-Conformer. Ji Won Kim was a co-author."
---

# VoxSRC 2023
^ [GIST](../experience/index.md), 2023
^ Co-author

Speaker diarization means working out who spoke when. Our system came fourth in Track 4 of the 2023 VoxCeleb Speaker Recognition Challenge (VoxSRC), with a diarization error rate (DER) of 4.88% on the test set.[^paper] It builds on [our 2022 system](voxsrc-2022-diarization.md).

[^paper]: By Dongkeon Park, **Ji Won Kim**, Kang Ryeol Kim, Do Hyun Lee and Hong Kook Kim. [Paper](https://arxiv.org/abs/2308.07788). All numbers on this page come from it.

## Finding speech, and overlapping speech

To find where anyone is talking, we averaged the predictions of two models, ResNet+LSTM and SincNet+LSTM.

To find where people talk over each other, we trained one ResNet+LSTM model on speech, overlap and speaker changes together. Overlap is rare in the data, so we weighted the binary cross-entropy loss to make up for it. We tuned the model for precision, with a very low beta in the F-beta score.

## Two ways to recognize a voice

Many systems rely on a single network to tell voices apart. We used two very different ones that complement each other.

- **MFA-Conformer** looks at several time scales and is good at global context. We tried three combinations of segment and hop length, and a 2.0-second segment with a 1.0-second hop worked best.
- **ResNet293** is a large convolutional network from Wespeaker. We ran it at a finer step, with segments of 1.5 seconds and a hop of 0.25 seconds.

On our validation set, VAL46, ResNet293 alone reached a DER of 3.65%, slightly better than the best MFA-Conformer at 3.83%.

## Grouping the voices

We reduced the embeddings to 128 dimensions with LDA, and scored them with two PLDA models blended together, one trained on VoxCeleb and one on VoxConverse. Agglomerative hierarchical clustering (AHC) grouped them into speakers, and a variational Bayesian HMM (VB-HMM) then corrected the boundaries.

## Combining everything

Finally we merged the output of ResNet293 and the three versions of MFA-Conformer with DOVER-Lap. That brought the DER down to 3.50% on VAL46, and to 4.88% on the challenge test set.

!figure voxsrc2023-errors
The merged system beat each one alone. Lower is better.

!figure voxsrc2023-years
One year of progress, both on the 2023 test set

## Stack

Speaker diarization, ResNet and Conformer embeddings, voice activity and overlap detection, PLDA clustering, DOVER-Lap ensembles.
