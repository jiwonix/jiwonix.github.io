---
title: "DCASE 2022"
description: "Joint fourth place in sound event detection at DCASE 2022, and joint second among systems without external resources. By first author Ji Won Kim."
---

# DCASE 2022
^ [GIST](../experience/index.md), 2022
^ First author

Name the sounds in a ten-second recording from a home, and mark when each one starts and stops. In Task 4 of this international challenge we finished joint fourth, with a ranking score of 1.47 where the baseline is 1.00. Among systems without external resources we came joint second, with the best score for timing, PSDS1.[^results]

[^results]: DCASE stands for Detection and Classification of Acoustic Scenes and Events. [Official results](https://dcase.community/challenge2022/task-sound-event-detection-in-domestic-environments-results), [technical report](https://dcase.community/documents/challenge2022/technical_reports/DCASE2022_Kim_103_t4.pdf).

## A kernel that chooses its size

Household sounds overlap and come in very different lengths, and an ordinary convolution looks at all of them through a window of one size.

We built a residual convolutional recurrent network with selective kernel attention, SKA-RCRNN. Its main part is a frequency-wise and channel-wise selective kernel (FCSK), which adjusts how wide the network looks, separately for each frequency and channel, depending on the sound it is given.

## A second model

We also built a separate system on EfficientNet-B2, pretrained on AudioSet. We extended it with the attention and aggregation from A2-FPN, a feature pyramid network, trained it with a mean teacher, and fine-tuned it on the challenge data. Our [APCC 2022](sed-apcc-2022-fpn.md) and [ICCE 2023](sed-icce-2023-efficientnet.md) papers describe this kind of model.

## Training in two stages

Most of the clips had only rough labels, or none. We used them in two stages.

- **Mean teacher.** We trained SKA-RCRNN as a student and a teacher, with a consistency loss that pushes the two to agree.
- **Noisy student.** That model wrote pseudo-labels for the clips without timed labels, using Monte Carlo (MC) dropout to account for its uncertainty. We then trained a new model on those labels, with noise added to make it more robust.

On the validation set, the second stage raised PSDS1 from 0.396 to 0.455.[^stage]

[^stage]: Table 2 of the [technical report](https://dcase.community/documents/challenge2022/technical_reports/DCASE2022_Kim_103_t4.pdf). The baseline scored 0.351.

!figure dcase2022-steps
The second stage made the biggest difference

## The final entry

We ran five-fold cross-validation with several weights (beta) for the semi-supervised loss, and combined the ten best models by F1 score.

On the evaluation set, the main entry scored 0.514 on PSDS1, and 0.713 on PSDS2, which rewards telling sounds apart. [The next year](dcase-2023-sed.md) we rebuilt the network and came first without ensembling.

## Stack

Sound event detection, mean-teacher semi-supervised learning, FCSK convolution, multi-label audio modeling, ensembles.
