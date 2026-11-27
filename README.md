# GEN_AI Lab — 2520030604

Weekly Generative AI lab exercises in Python. The labs move from making a first LLM API call to switching between providers, logging usage, comparing tokenizers, planning a token budget, running a baseline evaluation, and building a small autoregressive text generator.

| Week | Topic | Key files |
|------|-------|-----------|
| [Week 1](week1/) | First LLM call with the Gemini API | `main.py`, `list_models.py` |
| [Week 2](week2/) | Provider-agnostic LLM client (Gemini + Ollama) | `llm_client.py`, `main (1).py`, `test_client.py` |
| [Week 3](week3/) | Token usage, latency, cost logging to MongoDB, plus retries | `llm_client.py`, `usage_logger.py`, `main.py`, `test_client.py` |
| [Week 4](week4/) | Comparing BPE, WordPiece and SentencePiece tokenizers | `tokenizer_comparison.py` |
| [Week 5](week5/) | Token economics and budget/capacity planning | `budget.py`, `test_budget.py` |
| [Week 6](week6/) | Golden question set and baseline evaluation | `main.py`, `golden_set.json`, `baseline_results.csv` |
| [Week 7](week7/) | Autoregressive next-word text generation | `autoregression.py` |

## Getting started

```bash
git clone https://github.com/dhanving7-dot/GEN_AI_2520030604.git
cd GEN_AI_2520030604/week1
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Each week is self-contained. Open the week's folder, install its `requirements.txt`, and follow that week's README.

## Secrets

The `.env` files that hold API keys and connection strings are **not** committed. Each week's README lists the variables it needs. Create a `.env` file in that week's folder with those variables before running it.

## Prerequisites

- Python 3.10+
- A [Gemini API key](https://aistudio.google.com/app/apikey) (Weeks 1–3)
- [Ollama](https://ollama.com/) running locally with `llama3.2` pulled (Weeks 2, 3, 6): `ollama pull llama3.2`
- A MongoDB instance or Atlas connection string (Week 3)
