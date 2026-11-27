# Week 1 — First LLM Call with Gemini

Sends a first prompt to Google's Gemini API using the `google-genai` SDK.

## Files

- `main.py` sends the prompt *"What is Deep Learning? Explain in simple words?"* to `gemini-3.5-flash-lite` and prints the response.
- `list_models.py` lists every model your API key can access.

## Setup

```bash
pip install -r requirements.txt
```

Create `week1/.env`:

```
GEMINI_API_KEY=your_api_key_here
```

## Run

```bash
python list_models.py   # see available models
python main.py          # ask the model a question
```

## Concepts

- Loading secrets from a `.env` file with `python-dotenv`
- Creating a `genai.Client` and calling `models.generate_content`
