---
title: "DCASE 2023"
description: "First place in sound event detection without ensembling, and the Judges' Award, at DCASE 2023. How the system worked, by its first author, Ji Won Kim."
---

# DCASE 2023
^ [GIST](../experience/index.md), 2023
^ First author

Given ten seconds of household audio, name the sounds in it and mark when each one starts and stops. In this international challenge we came first of 15 teams without ensembling, second with it, and received the Judges' Award.[^results]

[^results]: [Official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results) for Task 4A, sound event detection with weak labels and synthetic soundscapes. DCASE stands for Detection and Classification of Acoustic Scenes and Events.

I was first author, with Sang Won Son, Yoonah Song and Hong Kook Kim at GIST, and Il Hoon Song and Jeong Eun Lim at Hanwha Vision.[^paper]

[^paper]: [Technical report](https://arxiv.org/abs/2306.06461). Workshop paper: [Label Filtering-Based Self-Learning for Sound Event Detection Using Frequency Dynamic Convolution with Large Kernel Attention](https://dcase.community/documents/workshop2023/proceedings/DCASE2023Workshop_Kim_34.pdf).

!figure dcase2023-certificate
The Judges' Award certificate, with the signatures blurred

## The task

There are ten kinds of indoor sound to find. Marking their start and stop times by hand is slow and subjective, so the task asks you to learn from synthetic recordings, clips with only rough labels, and clips with none. This is semi-supervised learning.

!figure sound-events
What the system has to produce. An example, not a real recording.

We had entered [the year before](dcase-2022-sed.md) and finished joint fourth, with a system that used no outside data. For 2023 I had two goals: rebuild the network, and make use of the very large AudioSet-2M dataset even though its YouTube audio sounds different from a recording made at home.

## Where our 2022 model fell short

Two things about that model needed to change.

Its convolutions treated the spectrogram like a picture, which assumes a pattern means the same thing wherever it appears. That is true of a photograph, where a dog on the left is still a dog on the right. It is not true of frequency. Shift a bark far enough up the spectrogram and it stops being a bark.

It also averaged its attention, and household sounds vary too much in length for that. A dish clinks once. A vacuum cleaner can fill the whole clip.

## A kernel that knows its frequency

Large self-supervised models were heavy to run and struggled to converge on so little data, so we combined two published ideas into one block, FDY-LKA, and replaced the residual blocks with it. It starts with frequency dynamic convolution (FDY), where the kernel changes with the frequency band.

Large kernel attention (LKA) follows, an idea from Visual Attention Networks. It combines depth-wise, dilated and point-wise convolutions to look across a much longer stretch of time. That helps with long sounds such as a vacuum cleaner, and with sounds that overlap.

With no outside data at all, this took PSDS1, a score that rewards exact timing, from the baseline's 0.359 to 0.471 on the validation set, a relative gain of 31%.[^valid]

[^valid]: Both numbers are in the development dataset column of the [official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results).

We then added embeddings from BEATs, a pretrained audio model, just before the recurrent layers. BEATs works on patches and our network works on time frames, so the two had to be lined up. We tried interpolation and average pooling, and kept both to give the ensemble more variety.

## Labels we made ourselves

Labels with start and stop times are slow to make by hand. Only 3,470 of the real clips had them. So we trained twice. The first stage used the challenge data and a mean teacher, where a model learns to agree with a running average of itself. Its models then labeled the rest of the data, and the second stage trained new models from scratch on everything.

<div class="wide"><table class="stages">
<thead><tr><th>Clips</th><th>First training</th><th>Second training</th></tr></thead>
<tbody>
<tr><th scope="row">Strongly labeled <small>3,470 real, 10,000 synthetic</small></th><td data-when="First"><div>Sounds and times, as given</div></td><td data-when="Second"><div>Sounds and times, as given</div></td></tr>
<tr><th scope="row">Weakly labeled <small>1,578</small></th><td data-when="First"><div>Sounds only, no times</div></td><td data-when="Second"><div class="ours">Times from our first model</div></td></tr>
<tr><th scope="row">Unlabeled <small>14,412</small></th><td data-when="First"><div>No labels, used through a mean teacher</div></td><td data-when="Second"><div class="ours">Sounds and times from our first model</div></td></tr>
<tr><th scope="row">AudioSet <small>outside data</small></th><td data-when="First"><div class="none">Not used</div></td><td data-when="Second"><div class="ours">Times from our first model, strictly filtered</div></td></tr>
</tbody></table></div>

AudioSet got the strictest treatment, to keep false positives out. We took the clips whose own labels matched our ten classes. A frame kept its new label only if the model was more than 0.5 sure of that frame, more than 0.7 sure of the whole clip, and AudioSet's own tag agreed.

With average pooling, the second stage raised PSDS1 on the validation set from 0.525 to 0.546, and PSDS2 from 0.776 to 0.808.[^stages]

[^stages]: Table 2 of the [technical report](https://arxiv.org/abs/2306.06461).

## What the filter did to AudioSet

AudioSet's own timed labels are lopsided. Across our ten classes there are 61,839 of them, and 54,640 are alarms. Only 226 are dogs. In the set we selected, alarms are down to 3,705 and dogs are up to 29,972.[^counts]

[^counts]: Our own count. These numbers are not in the papers.

<div class="wide"><table class="classes">
<thead><tr><th>Class</th><th>AudioSet's timed labels</th><th>The set we selected</th></tr></thead>
<tbody>
<tr><th scope="row">Alarm</th><td><div>54,640<i style="--n:54640"></i></div></td><td><div>3,705<i style="--n:3705"></i></div></td></tr>
<tr><th scope="row">Blender</th><td><div>211<i style="--n:211"></i></div></td><td><div>1,009<i style="--n:1009"></i></div></td></tr>
<tr><th scope="row">Cat</th><td><div>2,952<i style="--n:2952"></i></div></td><td><div>5,265<i style="--n:5265"></i></div></td></tr>
<tr><th scope="row">Dishes</th><td><div>1,284<i style="--n:1284"></i></div></td><td><div>7,594<i style="--n:7594"></i></div></td></tr>
<tr><th scope="row">Dog</th><td><div>226<i style="--n:226"></i></div></td><td><div>29,972<i style="--n:29972"></i></div></td></tr>
<tr><th scope="row">Electric shaver</th><td><div>213<i style="--n:213"></i></div></td><td><div>529<i style="--n:529"></i></div></td></tr>
<tr><th scope="row">Frying</th><td><div>322<i style="--n:322"></i></div></td><td><div>1,075<i style="--n:1075"></i></div></td></tr>
<tr><th scope="row">Running water</th><td><div>161<i style="--n:161"></i></div></td><td><div>1,701<i style="--n:1701"></i></div></td></tr>
<tr><th scope="row">Speech</th><td><div>1,053<i style="--n:1053"></i></div></td><td><div>33,075<i style="--n:33075"></i></div></td></tr>
<tr><th scope="row">Vacuum cleaner</th><td><div>777<i style="--n:777"></i></div></td><td><div>1,234<i style="--n:1234"></i></div></td></tr>
</tbody>
<tfoot><tr><th scope="row">Total</th><td><div>61,839</div></td><td><div>85,159</div></td></tr></tfoot>
</table></div>

## Scores

!figure dcase2023-ranking
The 15 teams without ensembling, and the two baselines[^ranking]

[^ranking]: Team ranking without ensembling, in the [official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results). Teams go by their submission codes.

These are the official numbers on the evaluation set. PSDS1 rewards getting the timing right. PSDS2 rewards not confusing one sound with another.

<table class="scores">
<thead><tr><th>System</th><th>PSDS1</th><th>PSDS2</th></tr></thead>
<tbody>
<tr><th scope="row">Challenge baseline</th><td>0.327</td><td>0.538</td></tr>
<tr><th scope="row">Challenge baseline with BEATs</th><td>0.510</td><td>0.798</td></tr>
<tr><th scope="row">Ours, no outside data</th><td>0.459</td><td>0.701</td></tr>
<tr><th scope="row">Ours with BEATs, first training</th><td>0.576</td><td>0.809</td></tr>
<tr><th scope="row"><strong>Ours with BEATs, second training</strong></th><td><strong>0.591</strong></td><td><strong>0.831</strong></td></tr>
<tr><th scope="row"><strong>Ours, 48 models together</strong></th><td><strong>0.611</strong></td><td><strong>0.846</strong></td></tr>
</tbody></table>

!figure dcase2023-classes
PSDS1 for each class, our best single system against the baseline with BEATs[^classes]

[^classes]: Class-wise results in the [official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results).

We gained most on dogs and dishes, the two hardest classes. Blenders were a tie.

!figure dcase2023-team
The team from GIST and Hanwha Vision, with the results on the screen[^photo]

[^photo]: Photo: GIST, via [보안뉴스](https://m.boannews.com/html/detail.html?idx=119044) and [EurekAlert](https://www.eurekalert.org/multimedia/989945), June 2023.

## The Judges' Award

The award goes to one team in each task, for the originality and quality of its work. We received it at the DCASE Workshop in Tampere, Finland, in September 2023.[^award]

[^award]: [News story in 대학저널, in Korean](https://dhnews.co.kr/news/view/1065571818400759).

!figure dcase2023-award
From left, Annamaria Mesaros, Sang Won Son, Ji Won Kim and Romain Serizel[^ceremony]

[^ceremony]: Photo: GIST, via [대학저널](https://dhnews.co.kr/news/view/1065571818400759). Annamaria Mesaros and Romain Serizel are the challenge coordinators who signed the award.

## Forty-eight models

The largest entry combined 48 versions of the system, from both stages, both ways of adding BEATs, and both the student and teacher models. Getting there took experiments with many random seeds, which kept eight A6000 and eight A100 GPUs busy.

## Stack

Sound event detection, semi-supervised learning, pseudo-labeling and label filtering, convolutional recurrent networks (CRNN), pretrained audio embeddings (BEATs), ensembles.
