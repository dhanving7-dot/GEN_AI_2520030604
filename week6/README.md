# Week 6 — Golden Set and Baseline Evaluation

Runs a baseline evaluation (release `v0.1`) of a local LLM against a curated "golden" question set and scores each answer by keyword coverage.

## Files

- `golden_set.json` holds 30 questions on LLM and tokenization topics. Each one has an `id`, the `question`, an `expected_answer`, the scoring `keywords` and a `source` reference.
- `main.py`:
  1. Loads the golden set.
  2. Sends each question to Ollama (`llama3.2`, `temperature=0` so results are reproducible).
  3. Scores each answer as the percentage of expected keywords found in it.
  4. Marks a question **PASS** if the score is at least 60%, **REVIEW** if it is below that, and **ERROR** if the request failed.
  5. Writes all results to `baseline_results.csv` and prints a summary.
- `baseline_results.csv` is the saved output of the baseline run.

## Setup

```bash
pip install -r requirements.txt
ollama pull llama3.2
```

Ollama must be running at `http://localhost:11434`. No API key is needed.

## Run

```bash
python main.py
```

## Output columns

`Question_ID, Question, Expected_Answer, LLM_Answer, Matched_Keywords, Missing_Keywords, Score, Status, Source, Model, Release`

## Concepts

- Golden datasets for regression-testing LLM behavior
- Deterministic decoding for reproducible baselines
- Simple automatic metrics such as keyword coverage, and where they fall short
