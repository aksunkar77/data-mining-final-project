# Hotel Booking Cancellation Prediction

> **Data Mining — Final Group Project**  
> Binary classification using the Hotel Booking Demand dataset.

This project investigates the factors associated with hotel booking cancellations and develops machine-learning models to estimate cancellation risk. The repository contains the analysis notebooks, documented preprocessing, shared evaluation protocol, team modeling experiments, and exported results.

## Project at a glance

| Item | Description |
|---|---|
| Task | Binary classification |
| Target | `is_canceled` (1 = canceled, 0 = not canceled) |
| Dataset | [Hotel Booking Demand — Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) |
| Part 1 processed data | 87,396 rows × 40 columns |
| Validation split | Stratified 70% train / 15% validation / 15% test |
| Random state | 42 |

## Key project outputs

### Part 1 — Data understanding and preparation

Part 1 has an executed-results notebook and a dedicated artifact collection. It includes data-quality checks, missing-value analysis, exploratory visualizations, statistical tests, feature engineering, mutual-information ranking, PCA analysis, and a processed dataset export.

- **[Open Part 1 executed results notebook](notebooks/Part1_Executed_Results.ipynb)**
- [Part 1 analysis notebook](notebooks/Part1.ipynb)
- **[Browse all Part 1 figures and tables](results/part1/)**
- [Part 1 findings and dataset summary](results/part1/README.md)

<details>
<summary><strong>Selected Part 1 findings</strong></summary>

- 119,390 original records and 32 columns were inspected.
- 31,994 exact duplicate rows were removed in the documented preprocessing.
- The resulting feature-engineered dataset contains 87,396 rows and 40 columns.
- Overall cancellation rate: 27.49%.
- City Hotel cancellation rate: 30.04%.
- Lead time median: 80 days for canceled bookings and 38 days for non-canceled bookings.
- 15 numeric principal components were needed to reach at least 90% cumulative explained variance in the exploratory PCA analysis.

These are descriptive results from the committed Part 1 artifacts; associations do not imply causation.
</details>

### Part 2 — Classification experiments

The team evaluates multiple models using a common dataset, stratified split, and validation metrics. The test partition is reserved for a final group decision and is not used for tuning or model selection.

| Contributor | Models | Validation comparison |
|---|---|---|
| Serekbol Aksunkar | Dummy baseline, Logistic Regression, KNN | [CSV](results/model_comparison_serekbol_validation.csv) |
| Bolegenova Ayaulym | Decision Tree, Random Forest | [CSV](results/model_comparison_ayaulym_validation.csv) |
| Kairzhan Tomiris | Gradient Boosting, Linear SVM | [CSV](results/model_comparison_gbsvm_validation.csv) |

The current validation tables show Gradient Boosting with the highest ROC-AUC (0.8996) and PR-AUC / Average Precision (0.7828) among the listed models. These are validation results, not final test-set performance or a final selected model.

- [Serekbol Part 2A notebook](notebooks/part2/Serekbol_Part2_A.ipynb)
- [Ayaulym Part 2B notebook](notebooks/part2/02_decision_tree_random_forest.ipynb)
- [Tomiris Part 2C notebook](notebooks/part2/tomiris_03_gradient_boosting_svm.ipynb)
- [Part 2 shared protocol](notebooks/PART2_SHARED_PROTOCOL.md)
- [All exported results](results/)

## Repository structure

```text
data-mining-final-project/
├── data/                  # Source and feature-engineered datasets + guidance
├── models/                # Model artifact guidance
├── notebooks/
│   ├── Part1.ipynb        # Part 1 analysis workflow
│   ├── Part1_Executed_Results.ipynb
│   ├── PART2_SHARED_PROTOCOL.md
│   └── part2/             # Team Part 2 modeling notebooks
├── reports/               # Project proposal and analysis plan
├── results/
│   ├── part1/              # Part 1 PNG figures, CSV tables, manifests
│   ├── confusion_matrices/ # Validation confusion-matrix figures
│   └── *.csv / *.json      # Model comparisons, predictions, metrics
├── src/                    # Shared modeling utilities
├── .github/workflows/      # Manual reproducibility workflow
└── requirements.txt
```

## Getting started

### 1. Set up Python

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS / Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Prepare the dataset

The repository currently includes the original `data/hotel_bookings.csv` and the feature-engineered `data/hotel_bookings_feature_engineered.csv`. The project notebooks expect these files at those paths. See [data/README.md](data/README.md) for dataset provenance and setup notes.

### 3. Explore the project

Start with the executed Part 1 results notebook, then read the shared Part 2 protocol before running any model notebook. The exported figures and tables are already available under `results/` for review without executing the notebooks.

## Reproducibility and evaluation

- All team members use the committed shared split files and dataset fingerprint.
- Preprocessing and transformations for model evaluation must be fit using training data only.
- Validation data is used for model comparison; the test partition must remain untouched until the group selects its final model.
- The notebook outputs are the source of truth for reported metrics.
- A manual GitHub Actions workflow is available under **Actions → Reproduce hotel booking project results → Run workflow**. A successful complete run is required before describing the entire pipeline as automatically reproduced.

## Team

- **Serekbol Aksunkar** — baseline, Logistic Regression, K-Nearest Neighbors; Part 1 results and shared utilities.
- **Bolegenova Ayaulym** — Decision Tree and Random Forest.
- **Kairzhan Tomiris** — Gradient Boosting and Linear SVM.

## Project documentation

- [Part 1 proposal](reports/part1_proposal.md)
- [Notebook guide](notebooks/README.md)
- [Part 2 notebook guide](notebooks/part2/README.md)
- [Results guide](results/README.md)
- [Dataset guide](data/README.md)
- [Model artifacts guide](models/README.md)
