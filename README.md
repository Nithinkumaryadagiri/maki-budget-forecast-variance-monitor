# Maki Budget Forecast Variance Monitor

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production finance software and contains no real company, customer or employee data.

## Purpose

Budgeting, forecasting and variance monitoring for monthly finance and operations reviews.

## Features

- Compares budget, actual and forecast values by department and cost category each month
- Calculates absolute and percentage variance with clear favourable and adverse labels
- Flags large variances that need an owner explanation before the monthly review
- Builds a simple rolling forecast from recent actuals plus known planned changes
- Summarises full year outlook so budgeting decisions use current evidence, not old plans

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[Budget plan] --> C[Variance calculation]
    B[Monthly actuals] --> C
    B --> D[Rolling forecast]
    E[Known planned changes] --> D
    C --> F[Owner explanations]
    D --> G[Full year outlook]
```

Budget rows are grouped by department and category. Variance logic is separate from forecast logic, and flags carry the threshold that triggered them so reviewers can audit every alert.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains three unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is synthetic and small, so results show logic rather than real finance performance.
- Excel and Sheets remain the review surface for a finance team, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and finance owner approval.
