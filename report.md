# AiQC AiDay 2026 — Repository Report

## Purpose of the AI Event

**AiDay 2026** is a 48-hour AI challenge event organized by **AiQC — AI & Quantum
Community** (16/07/2026 – 18/07/2026). Participants work through a set of quests —
from supervised-learning benchmarks to an ML-security CTF and a research-style
main quest — and are **graded as researchers, not as leaderboard chasers**: a
rigorous, well-argued result beats a lucky number. The event aims to give hands-on
experience with real datasets, honest evaluation protocols, feature engineering,
model selection, and scientific writing.

## Challenges at a Glance

| Quest | Master | Challenge | Task Type |
|---|---|---|---|
| **Main Quest — The Reviewer** | Mouadh Abderrahmane Assal | Critique, upgrade, and defend the LSTNet time-series paper under a frozen protocol | Research / critique |
| **Quest 1 — NER** | Zakaria Lourghi | Predict counts of 8 named-entity types in sentences | NLP / multi-output regression |
| **Quest 2 — Sentiment** | Zakaria Lourghi | Classify sentiment of noisy, homoglyph-corrupted text (−1/0/+1), scored by MAE | NLP / text classification |
| **Quest 3 — O'er The Land of The Free?** | — | ML-security CTF: recover a flag by exploiting a trained language model to unlock an AES-256-GCM-encrypted classifier | CTF / ML security |
| **Quest 4 — The BALBOL Benchmark** | — | Rebuild a Boston business-permit approval classifier (~151K train / 81K test), target 95.4% accuracy | Tabular classification |

## Technologies Used

Everything in this repository is built with **Python** and its standard
scientific stack:

- **Data handling** — pandas, NumPy
- **NLP** — spaCy (`en_core_web_sm`), TF-IDF (scikit-learn), Unidecode
- **Classical ML** — scikit-learn (Logistic Regression, SVM, Random Forest, Poisson/XGBoost boosting), XGBoost, LightGBM, CatBoost
- **Deep learning / security** — PyTorch, cryptography (AES-256-GCM)
- **Evaluation & tooling** — scikit-learn metrics (MAE, accuracy), Jupyter Notebook, matplotlib
- **Reports** — LaTeX (Main Quest paper + one-pager), Markdown

## Repository Structure

```
AI-DAY/
├── report.md                     # this file
├── .gitignore                    # excludes venvs, checkpoints, archives, LaTeX aux files
│
├── Main-Quest-MOUADH/            # Main Quest: LSTNet critique & upgrade
│   ├── report.md                 #   quest overview / protocol / how to run
│   ├── requirements.txt
│   ├── TimeSeriesDL.ipynb        #   naive baselines + Table-2 comparison
│   ├── AI_Day_Main_Quest.pdf     #   quest brief
│   ├── 1703.07015v3.pdf          #   target paper (LSTNet)
│   ├── PaperReport.tex/.pdf      #   3-page critique paper
│   ├── OnePagerReport.tex/.pdf   #   one-page summary
│   ├── {electricity,exchange_rate,solar_AL,traffic}.csv.gz   # datasets (gzipped)
│   └── baseline_results.csv, naive_vs_paper.csv, lstnet_paper_table2.csv
│
├── Quest1-ZAKI/                  # Quest 1: NER entity-count prediction
│   ├── report.md / requirements.txt
│   ├── NER.ipynb / NER.pdf       #   brief + solution notebook
│   └── CSVData/                  #   train / test / submissions
│
├── Quest2-ZAKI/                  # Quest 2: sentiment classification
│   ├── report.md / requirements.txt
│   ├── Meyoulin.ipynb            #   cleaning + TF-IDF + LR / stacking ensemble
│   └── CSVData/                  #   train / test / submissions
│
├── Quest3-ACHRAF/                # Quest 3: ML-security CTF
│   ├── report.md / requirements.txt
│   └── oer-the-land-of-the-free/ #   README, model.py, clf.py, crypto.py,
│                                 #   model_A.pt, model_B.pt.enc, flag_hash.txt
│
└── Quest4-ABIR/                  # Quest 4: BALBOL permit-approval benchmark
    ├── report.md / requirements.txt
    └── balbol-said-so/           #   README, DATA_DICTIONARY.md, BALBOL.ipynb,
                                  #   REPORT.ipynb, train/test CSVs, submissions
```

> **Note on data size:** the three largest raw datasets (`solar_AL`, `traffic`,
> `electricity`) are stored gzipped (`*.csv.gz`, together ~53 MB) because they
> exceed GitHub's 100 MB per-file limit uncompressed. Decompress with
> `gzip -d <file>.csv.gz` (or `pd.read_csv`, which handles gzip transparently)
> if a tool requires the plain `.csv`.

## How to Run

Each quest directory has its own `requirements.txt` and `report.md`:

```bash
cd <quest-directory>
pip install -r requirements.txt
jupyter notebook   # then open the quest's .ipynb
```

See a quest's `report.md` for its specific run instructions.
