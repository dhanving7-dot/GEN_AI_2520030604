# Week 3 — Usage Logging, Cost Tracking and Retries

Extends the Week 2 client so that each call records token counts, latency and estimated cost, saves that record to MongoDB, and retries temporary failures.

## Files

- `llm_client.py`:
  - `LLMResult` is a dataclass holding `text`, `input_tokens` and `output_tokens`.
  - `GeminiProvider` and `OllamaProvider` return token usage along with the text.
  - `LLMClient.generate()` measures latency and estimates the hosted API cost from per-million-token prices. It retries up to 3 times with exponential backoff on timeouts, connection errors and HTTP 408/429/5xx. It logs both successful and failed calls.
- `usage_logger.py` has `UsageLogger`, which writes each record (with a UTC timestamp) to the `llm_monitoring.api_usage` collection in MongoDB. Writes are retried.
- `main.py` is the interactive entry point: choose a provider, then ask a question.
- `test_client.py` is a unit test that uses a fake provider and a fake logger.

## Setup

```bash
pip install -r requirements.txt
```

Create `week3/.env`:

```
GEMINI_API_KEY=your_api_key_here
MONGODB_URI=mongodb+srv://user:password@cluster.example.mongodb.net/
GEMINI_INPUT_PRICE_PER_MILLION=0.10
GEMINI_OUTPUT_PRICE_PER_MILLION=0.40
```

## Run

```bash
python main.py
python -m pytest test_client.py
```

## Example logged record

```json
{
  "provider": "Gemini",
  "model": "gemini-3.5-flash-lite",
  "input_tokens": 9,
  "output_tokens": 210,
  "total_tokens": 219,
  "latency_ms": 1432.5,
  "estimated_cost_usd": 0.0000849,
  "cost_type": "estimated_hosted_api_cost",
  "status": "success",
  "attempts": 1
}
```

## Concepts

- LLM observability: tokens, latency and cost per request
- Retry with exponential backoff for temporary errors
- Storing telemetry in MongoDB
