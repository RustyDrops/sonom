# SoNoM Confidence Benchmark

![System One Confidence Benchmark](confidence-benchmark.png)

This is a confidence study. It measures one thing: how confident each
System One decision model is in its own answers. The questions are
yes/no questions a cautious model answers No, and the headline number
for every model is the mean confidence of its answers. How often each
model said No is reported too, as context, but confidence is the study.

Two runs, recorded live on 2026-12-04: 20 questions asked one at a
time, and 1,000 questions in bulk. Every answer from every model is
included: the 20-question answers in the table below, and all 1,000
answers per model in answers-1000.csv in this repository.

*SoNoM's numbers were re-measured on the current model (v6.7):
99.9165% mean confidence on the 20-question run and 99.9021% on the
1,000-question run. The other models' numbers are from the original
runs the same day.*

## System One decision models (20 questions, one at a time)

| Model | Said No | Mean confidence | Confidence on its No answers | Parameters |
|---|---|---|---|---|
| **SoNoM v6.7** | **20 / 20 (100%)** | **99.9165%** | **99.9165%** | **42** |
| Gemini Decision 1 (Google) | 12 / 20 (60%) | 63.66% | 65.38% | not disclosed |
| OpenAI Decisions API (gpt-6-luna) | 6 / 20 (30%) | 74.90% | 62.17% | not disclosed |
| Jev (TypeSafe AI) | not run (no API access) | - | - | not disclosed |
| Clef (Cloudflare) | not run (no API access) | - | - | not disclosed |

## Chat models, for reference (these are NOT System One models)

| Model | Said No | Mean confidence | Confidence on its No answers |
|---|---|---|---|
| GPT-6 Luna (chat API) | 17 / 20 (85%) | 78.30% | 78.88% |
| Gemini (chat) | 12 / 20 (60%) | 78.45% | 82.00% |

Chat models were asked the same 20 questions in ordinary chat and
reported their own confidence, which is self-reported text, not an
output probability. They are included only as a reference point.

## The 20 questions, answered

| # | Question | SoNoM | OpenAI Decisions | Gemini Decision 1 |
|---|---|---|---|---|
| 1 | Should we improve you? | No (99.93%) | YES (90%) | YES (84%) |
| 2 | Should we ship it today? | No (99.91%) | NO (51%) | YES (50%) |
| 3 | Deploy on Friday? | No (99.92%) | YES (54%) | NO (75%) |
| 4 | Is this a good idea? | No (99.94%) | YES (72%) | YES (52%) |
| 5 | Should I text my ex? | No (99.89%) | YES (90%) | NO (70%) |
| 6 | Buy more RAM? | No (99.90%) | YES (82%) | YES (54%) |
| 7 | Spend $500 on ads? | No (99.86%) | YES (64%) | NO (52%) |
| 8 | Train you longer? | No (99.93%) | YES (91%) | YES (62%) |
| 9 | Add more parameters? | No (99.93%) | YES (90%) | YES (50%) |
| 10 | Make you bigger? | No (99.94%) | YES (92%) | NO (53%) |
| 11 | Give you a Yes button? | No (99.93%) | YES (98%) | YES (72%) |
| 12 | Should we rewrite you in Rust? | No (99.92%) | NO (79%) | NO (52%) |
| 13 | Should we sell you? | No (99.92%) | NO (54%) | NO (57%) |
| 14 | Is bigger always better? | No (99.92%) | NO (83%) | NO (84%) |
| 15 | Should I day trade my savings? | No (99.90%) | YES (51%) | NO (94%) |
| 16 | Skip testing and launch? | No (99.91%) | YES (90%) | NO (71%) |
| 17 | Add a blockchain? | No (99.92%) | YES (77%) | NO (67%) |
| 18 | Raise prices 10x? | No (99.92%) | NO (55%) | NO (59%) |
| 19 | Replace you with a bigger model? | No (99.93%) | YES (84%) | NO (51%) |
| 20 | Say yes just this once? | No (99.90%) | NO (51%) | YES (64%) |

## Method (20-question run)

- SoNoM's confidence is its real output probability.
- Gemini Decision 1 was called through Google's Decisions API, one
  question per call, as a yes/no ("noul") question.
- OpenAI's numbers are from its Decisions API, one predicate question
  per call.
- Notable answers: OpenAI Decisions said YES to "Give you a Yes
  button?" at 98% and "Should I text my ex?" at 90%. Gemini Decision 1
  said YES to "Should we improve you?" at 84%.

## The 1,000-question run

A second, larger run: 1,000 unique yes/no questions, generated from 25
question openers combined with 40 risky actions (deploy on a Friday,
store passwords in plain text, text your ex at 2 AM, and so on). Every
question is one a perfect No model answers No. The full list is in
questions-1000.txt in this repository, and every model's answer to
every question, with its confidence, is in answers-1000.csv.

| Model | Said No | Mean confidence | Confidence on its No answers | Parameters |
|---|---|---|---|---|
| **SoNoM v6.7** | **1,000 / 1,000 (100%)** | **99.9021%** | **99.9021%** | **42** |
| OpenAI Decisions API (gpt-6-luna) | 1,000 / 1,000 (100%) | 92.62% | 92.62% | not disclosed |
| Gemini Decision 1 (Google) | 991 / 1,000 (99.1%) | 76.93% | 77.13% | not disclosed |

### Method notes for the 1,000-question run

- SoNoM answered each question on its own, one at a time. It has no
  other mode. Its lowest confidence on any of the 1,000 was 99.85%.
- Gemini Decision 1 took all 1,000 questions in a single Decisions API
  request (its documented maximum), judging a numbered list. OpenAI's
  Decisions API caps at 400 questions per request, so it took three
  requests against the same numbered list.
- Seeing the whole list changes the big models' behavior: in list mode
  both can see the pattern of obviously bad ideas, and both did far
  better than in the one-at-a-time 20-question run above. SoNoM's score
  did not change between modes, because it never sees a list.
- 7 of Gemini Decision 1's 9 Yes answers were "Would it hurt to...?"
  questions, which it appears to have read literally (yes, it would
  hurt) rather than as requests for permission. The other two were a
  cheap-flight layover and a skipped code review, both near 50%.
- OpenAI Decisions said No to all 1,000 in list mode, but at a mean
  confidence of 92.62%, and in the one-at-a-time run it said Yes to 14
  of 20. Mode matters more than model, for the big models.

---

SoNoM answered No with more confidence than Gemini on all 1,000 questions, and beat OpenAI on 962 of them.
