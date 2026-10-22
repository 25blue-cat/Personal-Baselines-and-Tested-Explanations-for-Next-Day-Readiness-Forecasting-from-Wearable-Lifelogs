# Personal Baselines and Tested Explanations for Next-Day Readiness Forecasting from Wearable Lifelogs

Code for the paper submitted to ICIIT 2027. The study forecasts next-morning self-reported readiness (0–10) from Fitbit data, training diaries and wellness forms in [PMData](https://datasets.simula.no/pmdata/) (16 participants, November 2019 – March 2020), and asks three questions:

- **RQ1** How much of next-day readiness is a stable difference between people, and which daily factors go with it within people?
- **RQ2** Which of ten regressors forecasts best under a time-ordered split within each participant, and does it beat persistence and the participant's running mean?
- **RQ3** Which of five explanation methods (TreeSHAP, KernelSHAP, LIME, permutation importance, split gain) is the most faithful and the most stable, and do personal-baseline features help for participants never seen in training?

Main results (test set, 392 days of 16 participants): Random Forest reached an MAE of 0.955, against 1.122 for persistence, 1.041 for the running mean and 1.011 for the 3-day mean; the reduction relative to the running mean was 8.2% (95% participant-bootstrap CI 3.8–12.6%, better for 13 of 16 participants). The four attribution methods were equally faithful, rankings were stable at group level but not at feature level, and personal-baseline features lowered the error for unseen participants.

## Repository layout

| Path | Content |
|---|---|
| `01_load_clean.ipynb` | Load the raw PMData files, convert to Oslo time, build a complete calendar per participant, clean with a log |
| `02_sql_features.ipynb` | Features in SQL (DuckDB, or SQLite as a fallback), personal baselines, dev/test split, leakage checks |
| `EDA/1_Business_Understanding_and_Analytic_Approach.ipynb` | Problem framing, research questions, hypotheses, data requirements |
| `EDA/2_Data_Understanding_and_Description.ipynb` | Participants, coverage, label distribution, data-quality checks |
| `EDA/3_Exploratory_Data_Analysis.ipynb` | Within-participant relations with next-day readiness (dev set) |
| `EDA/4_Statistical_Analysis_RQ1.ipynb` | ICC, permutation tests, within-participant regression; answer to RQ1 |
| `04_models_rq2.ipynb` | Baselines, ten models, time-ordered cross-validation, locked configuration, test results (RQ2) |
| `05_explanations_rq3.ipynb` | Five explanation methods with self-tests, deletion, stability, leave-one-participant-out (RQ3) |
| `06_figures_tables.ipynb` | Figures and LaTeX tables at paper size (reads only `results/`) |
| `07_paper_latex.ipynb` | Paper source and an automatic check of every number quoted in the paper |
| `src/style.py` | Shared plotting style |

Notebook outputs are cleared. Running the notebooks creates the following folders (not tracked by git):

| Path | Created by | Content |
|---|---|---|
| `data/` | `01`, `02`, `04`, `05` | Intermediate tables (parquet) and the manifests with input hashes |
| `sql/02_features.sql` | `02` | The SQL statements actually run (re-used by `04` for a sensitivity analysis) |
| `results/` | all notebooks | Result tables (CSV), including the cleaning log `table_cleaning_log.csv`, the feature dictionary `table_02_0_feature_dictionary.csv`, the locked RQ2 configuration `rq2_locked_config.json` and the LaTeX blocks of the paper's figures and tables |
| `figs/` | all notebooks | All figures; `figs/paper/` holds the paper versions (PNG and PDF) |
| `paper/`, `paper_overleaf.zip` | `07` | The assembled paper for Overleaf |

## Data

PMData is not included. Download it from <https://datasets.simula.no/pmdata/> (CC BY 4.0) and place it in a folder named `data_pm/` inside the project (or in a parent folder):

```
data_pm/
  participant-overview.xlsx
  p01/ fitbit/  pmsys/  googledocs/  ...
  ...
  p16/
```


## Running

```bash
pip install -r requirements.txt
```

Run the notebooks in this order (each one checks the MD5 hashes of its inputs against the manifests written by the previous ones and stops if they do not match):

1. `01_load_clean.ipynb`
2. `02_sql_features.ipynb`
3. `EDA/1` … `EDA/4`
4. `04_models_rq2.ipynb`
5. `05_explanations_rq3.ipynb` (the slowest step: KernelSHAP and the stability test take about 15 minutes or more)
6. `06_figures_tables.ipynb`
7. `07_paper_latex.ipynb` (writes `paper/` and `paper_overleaf.zip`; the ACM template files `acmart.cls` and `ACM-Reference-Format.bst` are copied from a `LaTeX-Templates/` folder next to the project if present)

The 21:00 data cut-off sensitivity analysis in `04_models_rq2` needs a second copy of the project run with `CUTOFF_HOUR = 21`; the notebook explains how, and skips the analysis if the file is missing.

`lightgbm`, `xgboost`, `duckdb`, `shap` and `statsmodels` are optional: missing models or checks are skipped with a message. Exact numbers can differ slightly across library versions; the versions used are recorded in `data/processed/manifest_04.json` and `manifest_05.json`.

## Notes

- An internal report notebook (`03`) is not part of the pipeline and is not included; the numbering of the remaining notebooks is kept.
- All selection steps (model, hyperparameters, target encoding, feature removal) use time-ordered cross-validation inside the development set; the configuration is written to `results/rq2_locked_config.json` before the test set is scored once.
- Confidence intervals use a participant-level bootstrap (1,000 resamples) and exact sign-flip tests over the 16 participants.

## Citation

If you use this code, please cite the paper (details to be added after publication) and the PMData dataset:

> V. Thambawita et al. 2020. PMData: a sports logging dataset. In *Proceedings of the 11th ACM Multimedia Systems Conference (MMSys '20)*, 231–236. https://doi.org/10.1145/3339825.3394926
