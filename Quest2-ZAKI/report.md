# Quest 2 — Sentiment Classification on Noisy Text

**Quest Master:** Zakaria Lourghi — AiQC AiDay 2026

## Quest Overview

Classify the sentiment of social-media-style messages whose text is heavily
corrupted with Unicode homoglyphs and leetspeak (e.g. `Ī fęÉŁ łĪκė` → "I felt
like"). Each example also carries the author's age group. The challenge is
text cleaning + classical ML, scored on an **ordinal** metric.

## Objective

Predict `sentiment` ∈ {negative, neutral, positive} for every test message,
encoded as **−1 / 0 / +1**, and minimize **MAE** (not plain accuracy — the
metric respects the ordinal distance between classes, so confusing negative
with positive costs twice as much as confusing it with neutral).

## Dataset

CSV files in `CSVData/`:

| File | Columns |
|---|---|
| `train_dataset_file.csv` | `sentiment` (negative/neutral/positive), `Age of User` (0-20, 21-30, 31-45, 46-60, …), `text` (corrupted Unicode) |
| `test_file.csv` | same features, labels hidden |
| `submission.csv`, `predictions.csv`, `ens_submission.csv` | submissions (`Id` + predicted sentiment) |

## Methodology

`Meyoulin.ipynb` implements two generations of the pipeline:

1. **Base pipeline — cleaning + TF-IDF + Logistic Regression.**
   - `clean_text()`: fold Unicode homoglyphs to ASCII with **Unidecode**,
     normalize leetspeak/noise, lowercase
   - word + character n-gram TF-IDF features, joined with SciPy `hstack`
   - Logistic Regression tuned for MAE on the −1/0/+1 target
   - validated with Stratified K-Fold

2. **Ensemble / stacking version.**
   Base learners, each reduced to a single expected-value score in
   [−1, +1] space (`P(neg)·(−1) + P(neu)·0 + P(pos)·+1`):
   - Logistic Regression (multinomial, class-balanced)
   - LinearSVC with sigmoid calibration (probabilities)
   - Complement Naive Bayes (strong on imbalanced text)
   - SGDClassifier (modified_huber loss → probabilities)
   - Ridge regression / LinearSVR (direct regression on −1/0/+1)
   - A RidgeCV meta-model combines the base scores (stacking)

## Technologies

- **Python** — pandas, NumPy, SciPy
- **scikit-learn** (TF-IDF, Logistic Regression, LinearSVC, ComplementNB,
  SGD, Ridge, StratifiedKFold, MAE)
- **Unidecode** for Unicode homoglyph folding

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook Meyoulin.ipynb
```

Data is read from `CSVData/` relative to this directory; submissions are written
next to the notebook.
