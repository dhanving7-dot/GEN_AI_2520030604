# Week 7 — Autoregressive Text Generation

A small, dependency-free demo of how language models generate text autoregressively: they predict one token, append it, and feed it back in as the next input.

## Files

- `autoregression.py`:
  1. Tokenizes a small training corpus into words.
  2. Builds a bigram model: for every word, the list of words that follow it in the corpus.
  3. Starting from `"the"`, repeatedly picks a random next word (weighted by how often it follows) for up to 10 steps.

## Run

```bash
python autoregression.py
```

Example output (it changes on each run because sampling is random):

```
Generated Text:
the student studied hard the teacher explained concepts students studied hard and
```

## Concepts

- Next-token prediction as the core loop of LLMs
- Feeding each output back in as the next input
- Why generation stops when a word has no known continuation
- How this toy bigram model relates to a transformer: same loop, but a much smarter predictor
