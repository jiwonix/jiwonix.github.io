---
title: "GIST"
description: "Ji Won Kim's master's research at GIST: sound event detection, speaker diarization, and audio classification that runs on a security camera."
---

# GIST
^ January 2022 to February 2024
^ Master's in Artificial Intelligence, GPA 3.75 out of 4.5
^ Gwangju Institute of Science and Technology

I did my master's in the Audio Intelligent Technology and Research Lab (AiTeR). I worked on finding and naming the sounds in a recording, on working out who spoke when, and on semi-supervised learning, which makes use of recordings with only rough labels, or none.

## Sound event detection

I was first author of our 2022 and 2023 entries to DCASE, an international challenge, and of three papers.

- [DCASE 2023](../projects/dcase-2023-sed.md): first of 15 teams without ensembling, second with it, and the Judges' Award. We built a network whose kernel changes with the frequency band, and trained it partly on labels that our own models had made and we had filtered.[^dcase23]
- [DCASE 2022](../projects/dcase-2022-sed.md): joint fourth, and joint second among systems without external resources. The network adjusts how wide it looks, separately for each frequency and channel.[^dcase22]
- Papers at the [DCASE 2023 Workshop](../projects/dcase-2023-sed.md), [ICCE 2023](../projects/sed-icce-2023-efficientnet.md) and [APCC 2022](../projects/sed-apcc-2022-fpn.md). The last two are about feature pyramids, which pick up both short and long sounds.

^ !figure thumbs/dcase2023 [DCASE 2023](../projects/dcase-2023-sed.md), first of 15 teams without ensembling

[^dcase23]: [Official results](https://dcase.community/challenge2023/task-sound-event-detection-with-weak-labels-and-synthetic-soundscapes-results), [technical report](https://arxiv.org/abs/2306.06461).

[^dcase22]: [Official results](https://dcase.community/challenge2022/task-sound-event-detection-in-domestic-environments-results), [technical report](https://dcase.community/documents/challenge2022/technical_reports/DCASE2022_Kim_103_t4.pdf).

## Speaker diarization

Speaker diarization means working out who spoke when. I was a co-author of our 2022 and 2023 entries to VoxSRC, an international challenge in speaker recognition.

- [VoxSRC 2023](../projects/voxsrc-2023-diarization.md): fourth place in Track 4, with an error rate of 4.88%. The system combined two very different networks for telling voices apart.[^vox23]
- [VoxSRC 2022](../projects/voxsrc-2022-diarization.md): third place in Track 4, with an error rate of 5.12%. The system compared voices over segments of one, two and three seconds.[^vox22]

^ !figure thumbs/voxsrc2022 [VoxSRC 2022](../projects/voxsrc-2022-diarization.md), third place

[^vox23]: [Paper](https://arxiv.org/abs/2308.07788).

[^vox22]: [Paper](https://arxiv.org/abs/2209.10357).

## Audio on a security camera
^ 2023 to 2024
^ Team lead

- Led the team behind [on-device audio classification for CCTV](../projects/cctv-ondevice-audio-classification.md), which detects abnormal sounds in real time on the camera itself, at about 30&nbsp;ms per inference.[^cctv]
- Took it from curating the recordings and distilling a small model to the port to C++.
- Checked it in internal QA and field tests, after which it was deployed to production cameras.

^ !figure thumbs/cctv [CCTV](../projects/cctv-ondevice-audio-classification.md)

[^cctv]: No public source. It was an industrial project.
