# Hotel Booking Cancellation Prediction

A group data-mining project that uses hotel reservation information to predict whether a booking will be canceled.

## Project

- **Project type:** Binary classification
- **Target:** `is_canceled` — `1` means canceled; `0` means not canceled
- **Dataset:** [Hotel Booking Demand (Kaggle)](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- **Team:** Serekbol Aksunkar, Bolegenova Ayaulym, Kairzhan Tomiris

The project examines reservation characteristics, prepares the dataset, explores cancellation patterns, builds classification models, and compares their performance. Model results are evaluated using a consistent data split and metrics appropriate for a potentially imbalanced binary target.

## Repository layout

```text
data-mining-final-project/
├── data/
│   └── README.md
├── notebooks/
│   ├── Part1.ipynb
│   ├── PART2_SHARED_PROTOCOL.md
│   ├── README.md
│   └── part2/
│       ├── README.md
│       └── Serekbol_Part2_A.ipynb
├── reports/
│   └── part1_proposal.md
├── results/
│   └── README.md
├── models/
│   └── README.md
├── src/
│   └── modeling_utils.py
├── requirements.txt
└── README.md
```

## Dataset setup

1. Download the CSV archive from the [Kaggle dataset page](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).
2. Extract `hotel_bookings.csv` into the repository's `data/` directory.
3. Run `notebooks/Part1.ipynb` from the first cell to the last cell.
4. Confirm that the notebook creates `data/hotel_bookings_feature_engineered.csv`.
5. Use this generated file for all Part 2 experiments.

The raw and processed CSV files are not stored in Git because they are data inputs generated or downloaded locally. See [data/README.md](data/README.md) for details.

## Environment setup

Python 3.10 or newer is recommended.

Create and activate a virtual environment, then install the project dependencies:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook
```

On macOS or Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

## Run order

1. Install the dependencies.
2. Download the original dataset into `data/`.
3. Run `notebooks/Part1.ipynb` completely.
4. Read `notebooks/PART2_SHARED_PROTOCOL.md` before running any Part 2 model.
5. Run the Part 2 notebooks using the same feature-engineered CSV and the shared split files.
6. Compare validation results across the team's models.
7. Select the final model as a group, then evaluate it once on the untouched test split.

Do not use the test split for hyperparameter tuning or model selection.

## Part 2 work allocation

- **Serekbol Aksunkar:** Dummy baseline, Logistic Regression, and K-Nearest Neighbors.
- **Bolegenova Ayaulym:** Decision Tree and Random Forest.
- **Kairzhan Tomiris:** Gradient Boosting and Linear SVM.

Each member records their validation metrics, tuning settings, confusion matrix, and generalization checks. The group-level comparison and final test evaluation are completed after all model results are available.

## Evaluation

The classification analysis reports accuracy, precision, recall, F1-score, ROC-AUC, Average Precision (PR-AUC), and confusion matrices. Hyperparameters are selected without using the test set. The final report and presentation should use values produced by running the notebooks, not assumed or copied performance figures.

## Project materials

- [Part 1 notebook](notebooks/Part1.ipynb)
- [Part 2 shared protocol](notebooks/PART2_SHARED_PROTOCOL.md)
- [Part 2 notebooks](notebooks/part2/)
- [Part 1 proposal](reports/part1_proposal.md)

