# Quest 1 — Named Entity Recognition: Predicting Entity Counts in Sentences

**Quest Master:** Zakaria Lourghi (z.lourghi@esi-sba.dz) — AiQC AiDay 2026

## Quest Overview

A classic NLP challenge: given an English sentence, predict how many entities of
8 different types it contains. Instead of token-level tagging, the task is framed
as **counting** — giving hands-on experience with feature extraction, model
design, and optimization techniques in NLP.

## Objective

Build a model that, for each sentence, outputs the count of each of the 8 entity
types; submissions are scored by **MAE** (mean absolute error) across the 8
count columns.

## Dataset

CSV files in `CSVData/`:

| File | Columns |
|---|---|
| `train_file.csv` | `Sentence` + 8 count targets: Geographical Entity, Organization, Person, Geopolitical Entity, Time indicator, Artifact, Event, Natural Phenomenon |
| `test_file_.csv` | `Sentence`, `Id` (labels hidden) |
| `train_eval.csv` | training-set predictions + per-column MAE report |
| `submission_regression.csv` | final submission: `Id` + 8 predicted counts |

## Methodology

The notebook `NER.ipynb` implements a two-stage pipeline:

1. **Stage 1 — spaCy zero-shot baseline.** Run the pretrained
   `en_core_web_sm` NER model over each sentence and bucket its predicted entity
   labels into the 8 target columns. No training involved — a pure reference
   point.
2. **Stage 2 — TF-IDF + spaCy features → multi-output regression.**
   Fine-tuning spaCy's NER is not possible here because the training data has
   only per-sentence **counts**, not character-span annotations. So the problem
   is treated as direct text → counts regression, which optimizes MAE directly:
   - TF-IDF vectors over sentences
   - spaCy-predicted per-label counts as features
   - **Stage 2b feature engineering:** POS-tag counts (proper nouns,
     cardinals, adjectives), capitalization signals (ALL-CAPS, digits),
     punctuation signals (quotes, parentheses), sentence-level statistics
   - **Poisson-loss gradient boosting (XGBoost)** — count targets (mostly
     0/1/2) fit a Poisson distribution better than squared error

## Technologies

- **Python** — pandas, NumPy, matplotlib
- **spaCy** (`en_core_web_sm`) for pretrained NER + POS tagging
- **scikit-learn** (TfidfVectorizer, metrics), SciPy
- **XGBoost** (Poisson-loss multi-output regression)

## How to Run

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
jupyter notebook NER.ipynb
```

Inputs are read from `CSVData/` relative to this directory; the final
submission file is `CSVData/submission_regression.csv`.
