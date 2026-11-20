# Main Quest — The Reviewer (LSTNet Critique)

**Quest Master:** Mouadh Abderrahmane Assal, Head of AI Research — AiQC AiDay 2026

## Quest Overview

The target is a 2018 SIGIR paper claiming a state-of-the-art deep-learning
architecture (**LSTNet**) for multivariate time-series forecasting — cited
thousands of times, with benchmark datasets still in use today. Participants act
as angry reviewers over 48 hours: find the methodological flaws with experimental
evidence, implement an improvement motivated by the critique, and defend the
contribution in a short paper.

Participants are **graded as researchers, not on a leaderboard** — a rigorous,
well-argued negative result beats a lucky number.

## Objective

Three tasks, in order:

1. **Critique** — find the cracks: run mandatory naive baselines first and audit
   the paper's claims against them.
2. **Upgrade** — design and implement an improvement motivated by the critique.
3. **Convince** — defend the work in a ≤3-page, two-column paper (Times New
   Roman 11pt, single-spaced) plus a presentation video.

## Dataset

Four classic multivariate forecasting datasets (stored gzipped here because the
raw CSVs exceed GitHub's file-size limit):

| File | Description |
|---|---|
| `electricity.csv.gz` | 321 client electricity consumption series (17 MB gz) |
| `exchange_rate.csv` | 8 daily exchange-rate series (0.5 MB) |
| `solar_AL.csv.gz` | 137 solar-plant power output series (8 MB gz) |
| `traffic.csv.gz` | 862 highway occupancy-rate sensors (28 MB gz) |

Reference artifacts included: `1703.07015v3.pdf` (target paper),
`AI_Day_Main_Quest.pdf` (quest brief), `baseline_results.csv`,
`naive_vs_paper.csv`, `lstnet_paper_table2.csv`.

## Methodology (frozen evaluation protocol)

- **Split:** chronological 60% / 20% / 20% train/validation/test per dataset.
  Test data is touched only for final reported numbers.
- **Metrics:** RSE and CORR at horizons h ∈ {3, 6, 12, 24} (h ∈ {3, 24} minimum).
- **Mandatory baselines** in every results table:
  1. Naive persistence (ŷ[t+h] = y[t])
  2. Seasonal naive (ŷ[t+h] = y[t+h−P])
  3. LSTNet (reproduced configuration)
  4. Your upgrade
- **Seeds:** mean over ≥ 3 seeds for any model you train (or justify a single
  seed). Reproducibility: a single `run_all.sh` / command list must regenerate
  every number in the paper.

Work performed here (`TimeSeriesDL.ipynb`): Step 1 runs the mandatory naive
baselines on all four datasets under the frozen protocol; Step 2 compares those
numbers against the 9 methods in the paper's Table 2 and flags the comparability
assumption. The critique paper is `PaperReport.tex` / `PaperReport.pdf`, with a
condensed `OnePagerReport.tex` / `.pdf`.

## Technologies

- **Python** — NumPy, pandas (data loading, splits, metrics)
- **LaTeX** — paper + one-pager (two-column format)
- Jupyter Notebook for the analysis workflow

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook TimeSeriesDL.ipynb
```

Rebuild the reports (requires a LaTeX distribution):

```bash
pdflatex PaperReport.tex
pdflatex OnePagerReport.tex
```

To use the gzipped datasets directly, `pd.read_csv("electricity.csv.gz")` works
without manual decompression.
