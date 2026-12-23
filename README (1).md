# Forest Fire Classification with Weka (Algerian Forest Fires Dataset)

Can weather conditions and fire-danger indices distinguish days with a fire from days without one?
This project compares four classifiers in **Weka 3.8.7** on the UCI *Algerian Forest Fires* dataset.

> Exploratory university project (AI / machine learning course). **Not an operational fire-alert tool.**

## Task
Binary classification: `fire` (higher risk) vs `not fire` (lower risk).
The dataset has no burned-area column, so regression on burned area was not possible.

## Data
- Source: [UCI Machine Learning Repository – Algerian Forest Fires Dataset](https://archive.ics.uci.edu/dataset/547/algerian+forest+fires+dataset), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Citation: Abid, F. (2019). *Algerian Forest Fires* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5KW4N
- Related paper: Abid, F. & Izeboudjen, N. (2020), AI2SD'2019, *Advances in Intelligent Systems and Computing*
- The data was cleaned and converted to ARFF for this project (see below); the original file is not claimed as my own work.
- 244 days, June–September 2012, two regions of Algeria (Bejaia and Sidi Bel-Abbès, 122 days each)
- Attributes: Temperature, RH, Ws, Rain, FFMC, DMC, DC, ISI, BUI, FWI (Canadian FWI system), plus `Region` and the target `Classes` (138 fire / 106 not fire)

## Preprocessing (`nettoyage.py`)
| Problem | Action |
|---|---|
| Empty first line (Weka could not read the CSV) | Removed |
| Spaces in column names and values | Stripped |
| One malformed row (14/07/2012, Sidi): `14.6 9` in one cell | Repaired as DC = 14.6, ISI = 9 (assumption) |
| Two regions stacked without a label | Added `Region` (first 122 rows = Bejaia, last 122 = Sidi) |
| `day`, `month`, `year` | Dropped (year is constant) |

Result: 244 instances, 12 attributes, no missing values, no row removed.

## Protocol
- Weka 3.8.7 Explorer, default parameters (J48 `-C 0.25 -M 2`, RandomForest `-I 100 -S 1`, Logistic `-R 1.0E-8`), ZeroR as baseline
- 10-fold stratified cross-validation, seed 1, identical for all models
- Scenario A: all attributes. Scenario B: without FWI, ISI, BUI (`Remove -R 8-10`)

## Results (class `fire`)
| Model | Scenario | Accuracy | Precision | Recall | F1 | AUC | Confusion (TP FN / FP TN) |
|---|---|---|---|---|---|---|---|
| ZeroR | A | 56.56 % | 0.566 | 1.000 | 0.723 | 0.483 | 138 0 / 106 0 |
| J48 | A | 95.90 % | 0.951 | 0.978 | 0.964 | 0.974 | 135 3 / 7 99 |
| J48 | B | 96.72 % | 0.964 | 0.978 | 0.971 | 0.988 | 135 3 / 5 101 |
| RandomForest | A | 98.36 % | 0.979 | 0.993 | 0.986 | 0.999 | 137 1 / 3 103 |
| RandomForest | B | 97.54 % | 0.971 | 0.986 | 0.978 | 0.997 | 136 2 / 4 102 |
| Logistic | A | 97.13 % | 0.965 | 0.986 | 0.975 | 0.989 | 136 2 / 5 101 |
| Logistic | B | 97.54 % | 0.978 | 0.978 | 0.978 | 0.998 | 135 3 / 3 103 |

InfoGain ranking: FFMC 0.945, ISI 0.939, FWI 0.815, BUI 0.482, DMC 0.474, DC 0.416, Rain 0.385, Temperature 0.220, RH 0.169, Ws 0.034, Region 0.020.

![FFMC vs FWI](images/ffmc_vs_fwi.png)
![J48 tree](images/j48_tree_scenarioA.png)

## Interpretation and limits
- The three real models reach 96–98 % versus 56.6 % for the baseline; differences between them are 1–3 instances out of 244, so they are comparable.
- Scores are high partly because the indices are computed from the weather and are strongly correlated. FFMC stays in scenario B and carries most of the information, so scenario B does not show that the indices are useless.
- Logistic coefficients are unstable (multicollinearity) and should not be interpreted.
- Small dataset, two regions, one season, binary target, no vegetation or human-cause data.

## Reproduce
1. Put the original `Algerian_forest_fires_dataset_UPDATE.csv` next to `nettoyage.py` and run `python nettoyage.py` (no extra packages needed). It writes `algerian_clean.csv` and `algerian_clean.arff`.
2. Open `algerian_clean.arff` in Weka, Classify tab, 10-fold cross-validation, default parameters. J48 should give 95.9016 %.

## Files
`nettoyage.py`, `algerian_clean.arff`, `algerian_clean.csv`, `algerian_scenarioB.arff`, `slides/` (presentation), `images/`.

## Note on tools
Weka for the experiments. An AI assistant (Claude) helped with the cleaning script and the presentation material.

Author: Khalil Soumri
