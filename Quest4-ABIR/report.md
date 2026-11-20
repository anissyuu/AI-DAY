# Quest 4 — The BALBOL Benchmark: Boston Business-Permit Approvals

**AiQC AiDay 2026**

## Quest Overview

The model known as **BALBOL** once claimed *"Final benchmark: 95.4% accuracy.
Verified. By me."* — then its cluster caught fire and every artifact of how it
reached that number was lost. The dataset survived. Your job: **rebuild the
model and reproduce BALBOL's 95.4% accuracy** on held-out permit applications,
then defend your design choices in a written report.

## Objective

Predict `approved` (1 = approved, 0 = denied) for every test application.
Metric: **classification accuracy**. Grading is two components:

1. **Leaderboard (40%)** — accuracy on the held-out test set
2. **Technical defense (60%)** — ≤2 pages + code justifying the final model:
   what you did, what you tried and discarded and why, how you validated, and
   how far the problem can be pushed

## Dataset

Files in `balbol-said-so/` (~151K train / ~81K test, 25 columns, **zero missing
values**, target split ≈ 62% approved / 38% denied):

| File | What it is |
|---|---|
| `train.csv` (20 MB) | 151,234 records **with** the `approved` label |
| `test.csv` (11 MB) | 81,433 records **without** the label |
| `sample_submission.csv` | submission format: `application_id`, `approved` |
| `DATA_DICTIONARY.md` | column-by-column description |

Features: `area_sqft`, `zoning_code`, `neighborhood`, `business_type`,
`prior_violations`, `completeness_score`, `reviewer_workload`, `num_employees`,
`parking_spaces`, `floors`, `has_liquor_license`, `lot_frontage_ft`,
`application_fee`, `submitted_date`, `prior_permits`, `sprinkler_system`,
`historic_district`, `reviewer_id`, `intake_channel`, `inspector_score`,
`submission_time_ms`, `fee_per_sqft`, `building_volume_est`.

**The catch:** the data is exported from several legacy municipal systems — the
same quantity appears in different formats across rows (`"1,300"` vs
`"2526 sqft"`, feet vs inches, mixed date styles, boolean encodings, casing
variations). Normalizing is part of the job.

## Methodology

Documented in `REPORT.ipynb`; exploration/training in `BALBOL.ipynb`.

1. **Preprocessing pipeline** — a single `clean()` function applied identically
   to train and test:
   - numeric cleaning (`area_sqft` strip units/separators, `lot_frontage_ft`
     unit detection with inches→feet conversion, `$` stripping on fees)
   - boolean normalization (`t/true/yes/y/1` → 1)
   - date parsing on `submitted_date`; `submission_time_ms` as millisecond-of-day
   - **zoning code ordinal encoding**: normalize casing/spaces, then split into
     `zoning_type` (R→1 residential, C→2 commercial, I→3 industrial) and
     `zoning_tier` (numeric tier)
   - text normalization of `neighborhood` / `business_type`
2. **Final feature set:** 30 features — cleaned numerics, frequency encoding
   for categoricals, plus engineered `fee_per_sqft` and `building_volume_est`.
3. **Model comparison** — five classifiers on an 80/20 stratified split:

   | Model | Validation accuracy |
   |---|---|
   | Logistic Regression | 0.8360 |
   | Random Forest | 0.9090 |
   | XGBoost | 0.9267 |
   | **LightGBM** | **0.9288** (best; small 0.0087 overfit gap) |
   | CatBoost | 0.9261 |

4. **Submission** — best model predicts `test.csv`; see
   `submission_lightgbm.csv` / `submission_xgboost.csv`.

## Technologies

- **Python** — pandas, NumPy, matplotlib
- **scikit-learn** (Logistic Regression, Random Forest, pipelines,
  train/test splits, metrics)
- **XGBoost, LightGBM, CatBoost** (gradient boosting)
- Jupyter Notebook for the report and experiments

## How to Run

```bash
cd balbol-said-so
pip install -r ../requirements.txt
jupyter notebook REPORT.ipynb      # full model development report
jupyter notebook BALBOL.ipynb      # experiments & model training
```

Produce a submission CSV with columns `application_id`, `approved` — one row
per test application, matching `sample_submission.csv`.
