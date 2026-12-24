---
title: "Emotional comments on the news"
description: "A 2017 sequence-to-sequence model that wrote emotional comments on Korean news articles. Ji Won Kim was an undergraduate co-author."
---

# Emotional comments on the news
^ HCLT, 2017
^ Co-author, as an undergraduate

"Automatic Generation of Emotional Comments on News-Articles using Sequence-to-Sequence Model", presented at the Annual Conference on Human and Language Technology (HCLT) in Korea, 2017.[^paper] By Chun-Young Park, Yo-Han Park, Hye-Ji Jeong, **Ji Won Kim**, Yong-Seok Choi and Kong Joo Lee.

[^paper]: [KoreaScience](https://koreascience.kr/article/CFKO201712470015356.page), [PDF in Korean](https://koreascience.kr/article/CFKO201712470015356.pdf).

## The idea

This was conditional text generation: given a Korean news article, a sequence-to-sequence (seq2seq) model wrote a comment that matched an emotion. There were four models: one for positive comments, one for negative, one with profanity and one without.

!figure news-comments
Comments picked for each model, from 139,953 articles and 16.6 million comments[^data]

[^data]: Tables 1 and 3 of the [paper](https://koreascience.kr/article/CFKO201712470015356.pdf).

It was early undergraduate research with neural text generation, years before today's large language models.

## Stack

Natural language processing (NLP), seq2seq models, text generation, Korean.
