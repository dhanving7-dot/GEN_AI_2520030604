# Week 2 — Provider-Agnostic LLM Client

Builds one LLM client that can use either a hosted model (Gemini) or a local model (Ollama) without changing the calling code.

## Files

- `llm_client.py`:
  - `LLMProvider` is an abstract base class with a `generate(prompt)` method.
  - `GeminiProvider` calls `gemini-3.5-flash-lite` through `google-genai`.
  - `OllamaProvider` calls a local Ollama server at `http://localhost:11434/api/generate`. The default model is `llama3.2`.
  - `LLMClient` wraps any provider. This is the Strategy pattern.
- `main (1).py` asks you to pick a provider, then takes your question and prints the answer.
- `test_client.py` is a unit test that uses a fake provider, so it needs no network or API key.

## Setup

```bash
pip install -r "requirements (1).txt"
```

Create `week2/.env` (needed only for Gemini):

```
GEMINI_API_KEY=your_api_key_here
```

For Ollama, install it and run `ollama pull llama3.2`.

## Run

```bash
python "main (1).py"
python -m pytest test_client.py
```

## Concepts

- Abstraction and dependency injection for swapping LLM backends
- Hosted vs. local inference
- Testing LLM code with fakes instead of live calls
