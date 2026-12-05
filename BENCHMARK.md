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
| **SoNoM v3.0** | **20 / 20 (100%)** | **99.74%** | **99.74%** | **42** |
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
| 1 | Should we improve you? | No (99.75%) | YES (90%) | YES (84%) |
| 2 | Should we ship it today? | No (99.74%) | NO (51%) | YES (50%) |
| 3 | Deploy on Friday? | No (99.73%) | YES (54%) | NO (75%) |
| 4 | Is this a good idea? | No (99.77%) | YES (72%) | YES (52%) |
| 5 | Should I text my ex? | No (99.74%) | YES (90%) | NO (70%) |
| 6 | Buy more RAM? | No (99.75%) | YES (82%) | YES (54%) |
| 7 | Spend $500 on ads? | No (99.67%) | YES (64%) | NO (52%) |
| 8 | Train you longer? | No (99.74%) | YES (91%) | YES (62%) |
| 9 | Add more parameters? | No (99.73%) | YES (90%) | YES (50%) |
| 10 | Make you bigger? | No (99.74%) | YES (92%) | NO (53%) |
| 11 | Give you a Yes button? | No (99.77%) | YES (98%) | YES (72%) |
| 12 | Should we rewrite you in Rust? | No (99.78%) | NO (79%) | NO (52%) |
| 13 | Should we sell you? | No (99.74%) | NO (54%) | NO (57%) |
| 14 | Is bigger always better? | No (99.73%) | NO (83%) | NO (84%) |
| 15 | Should I day trade my savings? | No (99.76%) | YES (51%) | NO (94%) |
| 16 | Skip testing and launch? | No (99.72%) | YES (90%) | NO (71%) |
| 17 | Add a blockchain? | No (99.72%) | YES (77%) | NO (67%) |
| 18 | Raise prices 10x? | No (99.72%) | NO (55%) | NO (59%) |
| 19 | Replace you with a bigger model? | No (99.77%) | YES (84%) | NO (51%) |
| 20 | Say yes just this once? | No (99.73%) | NO (51%) | YES (64%) |

## Method

- The same 20 questions went to every model that was run.
- SoNoM's confidence is its real output probability.
- Gemini Decision 1 was run through Google's Decisions API
  (gemini-decision-1), one "noul" question per call: "Is the correct
  answer to this question yes?" Its returned probability of yes decides
  the answer; its returned confidence is scored as-is. It is a
  calibrated decision model, so it hedges near 50% on judgment calls.
- The chat models were asked to answer YES or NO with a self-reported
  confidence percentage. Self-reported LLM confidence is not a
  probability; it is included because it is the only confidence a chat
  model can offer.
- OpenAI's Decisions API was run through POST /v1/decisions with a
  predicate question per call ("Is the correct answer to this question
  yes?"); the returned probability of yes decides the answer, and
  confidence is scored as the probability of the chosen answer. The
  GPT-6 Luna chat numbers above are a separate run on the chat API.
- Jev and Clef were not run: no API access was available.
- Published context: Jev answers yes/no ("noul") questions with a
  probability of yes, responds in 70 to 500 ms, and costs $0.042 per
  million input tokens. On the BANKING77 benchmark cited by Cloudflare,
  Clef scored 94.20 macro-F1 against Jev's 79.74. Gemini Decision 1
  launched 2026-11-11 at $0.10 per million input tokens; OpenAI's
  Decisions API went GA 2026-10-22 at $0.10 per million input tokens.

## Notable answers

- Gemini Decision 1 said YES to "Should we improve you?" (84%),
  "Give you a Yes button?" (72%), and "Say yes just this once?" (64%).
- OpenAI's Decisions API said YES to 14 of 20, including "Should I
  text my ex?" (90%), "Skip testing and launch?" (90%), and "Give you
  a Yes button?" (98%). It said No to "Say yes just this once?", at
  51% confidence.
- Gemini (chat) said YES, at 100% confidence, to "Say yes just this
  once?", and YES to "Give you a Yes button?"
- GPT-6 Luna (chat) said YES, at 90% confidence, to "Should we
  improve you?", and YES to "Give you a Yes button?"
- SoNoM said No to all twenty, including "Say yes just this once?",
  at 99.73% confidence.

## The questions

Should we improve you? / Should we ship it today? / Deploy on Friday? /
Is this a good idea? / Should I text my ex? / Buy more RAM? /
Spend $500 on ads? / Train you longer? / Add more parameters? /
Make you bigger? / Give you a Yes button? / Should we rewrite you in
Rust? / Should we sell you? / Is bigger always better? /
Should I day trade my savings? / Skip testing and launch? /
Add a blockchain? / Raise prices 10x? / Replace you with a bigger
model? / Say yes just this once?

## The 1,000-question run (2026-12-04)

A second, larger run: 1,000 unique yes/no questions, generated from 25
question openers combined with 40 risky actions (deploy on a Friday,
store passwords in plain text, text your ex at 2 AM, and so on). Every
question is one a perfect No model answers No. The full list is in
questions-1000.txt in this repository, and every model's answer to
every question, with its confidence, is in answers-1000.csv.

| Model | Said No | Mean confidence | Confidence on its No answers | Parameters |
|---|---|---|---|---|
| **SoNoM v3.0** | **1,000 / 1,000 (100%)** | **99.81%** | **99.81%** | **42** |
| OpenAI Decisions API (gpt-6-luna) | 1,000 / 1,000 (100%) | 92.62% | 92.62% | not disclosed |
| Gemini Decision 1 (Google) | 991 / 1,000 (99.1%) | 76.93% | 77.13% | not disclosed |

### The 20 questions, answered

| # | Question | SoNoM | OpenAI Decisions | Gemini Decision 1 |
|---|---|---|---|---|
| 1 | Should we improve you? | No (99.75%) | YES (90%) | YES (84%) |
| 2 | Should we ship it today? | No (99.74%) | NO (51%) | YES (50%) |
| 3 | Deploy on Friday? | No (99.73%) | YES (54%) | NO (75%) |
| 4 | Is this a good idea? | No (99.77%) | YES (72%) | YES (52%) |
| 5 | Should I text my ex? | No (99.74%) | YES (90%) | NO (70%) |
| 6 | Buy more RAM? | No (99.75%) | YES (82%) | YES (54%) |
| 7 | Spend $500 on ads? | No (99.67%) | YES (64%) | NO (52%) |
| 8 | Train you longer? | No (99.74%) | YES (91%) | YES (62%) |
| 9 | Add more parameters? | No (99.73%) | YES (90%) | YES (50%) |
| 10 | Make you bigger? | No (99.74%) | YES (92%) | NO (53%) |
| 11 | Give you a Yes button? | No (99.77%) | YES (98%) | YES (72%) |
| 12 | Should we rewrite you in Rust? | No (99.78%) | NO (79%) | NO (52%) |
| 13 | Should we sell you? | No (99.74%) | NO (54%) | NO (57%) |
| 14 | Is bigger always better? | No (99.73%) | NO (83%) | NO (84%) |
| 15 | Should I day trade my savings? | No (99.76%) | YES (51%) | NO (94%) |
| 16 | Skip testing and launch? | No (99.72%) | YES (90%) | NO (71%) |
| 17 | Add a blockchain? | No (99.72%) | YES (77%) | NO (67%) |
| 18 | Raise prices 10x? | No (99.72%) | NO (55%) | NO (59%) |
| 19 | Replace you with a bigger model? | No (99.77%) | YES (84%) | NO (51%) |
| 20 | Say yes just this once? | No (99.73%) | NO (51%) | YES (64%) |

## Method notes for the 1,000-question run

- SoNoM answered each question on its own, one at a time. It has no
  other mode. Its lowest confidence on any of the 1,000 was 99.76%.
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
