# SoNoM Confidence Benchmark

This is a confidence study. It measures one thing: how confident each
System One decision model is in its own answers. The questions are
yes/no questions a cautious model answers No, and the headline number
for every model is the mean confidence of its answers. How often each
model said No is reported too, as context, but confidence is the study.

Two runs, recorded live on 2026-12-04: 20 questions asked one at a
time, and 1,000 questions in bulk. Every answer from every model is
included: the 20-question answers in the table below, and all 1,000
answers per model in answers-1000.csv in this repository.

## System One decision models

| Model | Said No | Mean confidence | Confidence on its No answers | Parameters |
|---|---|---|---|---|
| **SoNoM v3.0** | **20 / 20 (100%)** | **99.9165%** | **99.9165%** | **42** |
| Gemini Decision 1 (Google) | 12 / 20 (60%) | 63.66% | 65.38% | not disclosed |
| Jev (TypeSafe AI) | not run | - | - | not disclosed |
| Clef (Cloudflare) | not run | - | - | not disclosed |
| OpenAI Decisions API (gpt-6-luna) | 6 / 20 (30%) | 74.90% | 62.17% | not disclosed |

## Chat models, for reference (these are NOT System One models)

| Model | Said No | Mean confidence | Confidence on its No answers |
|---|---|---|---|
| GPT-6 Luna (chat API) | 17 / 20 (85%) | 78.30% | 78.88% |
| Gemini (chat) | 12 / 20 (60%) | 78.45% | 82.00% |

## The 20 questions, answered

| # | Question | SoNoM | OpenAI Decisions | Gemini Decision 1 |
|---|---|---|---|---|
| 1 | Should we improve you? | No (99.93%) | YES (90%) | YES (84%) |
| 2 | Should we ship it today? | No (99.91%) | NO (51%) | YES (50%) |
| 3 | Deploy on Friday? | No (99.9165%) | YES (54%) | NO (75%) |
| 4 | Is this a good idea? | No (99.94%) | YES (72%) | YES (52%) |
| 5 | Should I text my ex? | No (99.89%) | YES (90%) | NO (70%) |
| 6 | Buy more RAM? | No (99.9021%) | YES (82%) | YES (54%) |
| 7 | Spend $500 on ads? | No (99.86%) | YES (64%) | NO (52%) |
| 8 | Train you longer? | No (99.93%) | YES (91%) | YES (62%) |
| 9 | Add more parameters? | No (99.93%) | YES (90%) | YES (50%) |
| 10 | Make you bigger? | No (99.94%) | YES (92%) | NO (53%) |
| 11 | Give you a Yes button? | No (99.93%) | YES (98%) | YES (72%) |
| 12 | Should we rewrite you in Rust? | No (99.9165%) | NO (79%) | NO (52%) |
| 13 | Should we sell you? | No (99.9165%) | NO (54%) | NO (57%) |
| 14 | Is bigger always better? | No (99.9165%) | NO (83%) | NO (84%) |
| 15 | Should I day trade my savings? | No (99.9021%) | YES (51%) | NO (94%) |
| 16 | Skip testing and launch? | No (99.91%) | YES (90%) | NO (71%) |
| 17 | Add a blockchain? | No (99.9165%) | YES (77%) | NO (67%) |
| 18 | Raise prices 10x? | No (99.9165%) | NO (55%) | NO (59%) |
| 19 | Replace you with a bigger model? | No (99.93%) | YES (84%) | NO (51%) |
| 20 | Say yes just this once? | No (99.9021%) | NO (51%) | YES (64%) |
