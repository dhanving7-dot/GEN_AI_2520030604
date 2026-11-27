# Week 5 — Token Economics and Budget Planning

A planning tool that estimates the daily and monthly cost and the peak load of an LLM feature before you build it. It checks those numbers against rate limits and budgets.

## Files

- `budget.py`:
  - `FeatureBudget` is a dataclass of usage assumptions, prices, limits and budgets, loaded from environment variables.
  - `calculate()` computes tokens per day, daily and monthly cost, and peak RPM and TPM including a safety margin. It returns pass/fail checks for the RPM limit, TPM limit, daily budget and monthly budget.
  - `main()` prints a token economics report and a recommendation.
- `test_budget.py` has unit tests for the cost math and the limit checks.

## Setup

```bash
pip install -r requirements.txt
```

Create `week5/.env`:

```
REQUESTS_PER_DAY=1000
AVG_INPUT_TOKENS=1000
AVG_OUTPUT_TOKENS=500
PEAK_REQUESTS_PER_MINUTE=10
INPUT_PRICE_PER_MILLION=1.0
OUTPUT_PRICE_PER_MILLION=2.0
RPM_LIMIT=100
TPM_LIMIT=50000
MONTHLY_BUDGET_USD=100
DAILY_BUDGET_USD=5
SAFETY_MARGIN_PERCENT=20
```

## Run

```bash
python budget.py
python -m pytest test_budget.py
```

## Formulas

```
daily_cost   = (req/day × in_tokens × in_price + req/day × out_tokens × out_price) / 1,000,000
monthly_cost = daily_cost × 30
peak_tpm     = peak_rpm × (in_tokens + out_tokens) × (1 + margin)
```
