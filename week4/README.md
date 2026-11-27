# Week 4 — Tokenizer Comparison

Compares how three subword tokenization methods split the same sentence in English, Telugu and Hindi.

| Method | Hugging Face model |
|--------|--------------------|
| BPE (Byte Pair Encoding) | `gpt2` |
| WordPiece | `bert-base-multilingual-cased` |
| SentencePiece | `xlm-roberta-base` |

## Files

- `tokenizer_comparison.py` loads each tokenizer and, for each language, prints the tokens, the token IDs and the token count.

## Setup

```bash
pip install -r requirements.txt
```

The first run downloads the tokenizers from the Hugging Face Hub. No API key is needed.

## Run

```bash
python tokenizer_comparison.py
```

## What to look for

- GPT-2's byte-level BPE was trained mostly on English. It breaks Telugu and Hindi into many byte-level pieces, so the token counts are high.
- Multilingual WordPiece and SentencePiece (XLM-R) handle Indic scripts much more efficiently.
- The token count drives API cost and context-window usage, so the choice of tokenizer matters for non-English text.
