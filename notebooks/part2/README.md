# Part 2 — Classification Models

This folder contains the individual modeling notebooks for the Hotel Booking Cancellation Prediction project.

## Serekbol Aksunkar

**Notebook:** [Serekbol_Part2_A.ipynb](Serekbol_Part2_A.ipynb)

The notebook covers:
- a majority-class DummyClassifier baseline;
- Logistic Regression, including cross-validated hyperparameter tuning;
- K-Nearest Neighbors (KNN), including cross-validated hyperparameter tuning;
- class-distribution analysis;
- validation metrics: accuracy, precision, recall, F1-score, ROC-AUC, and Average Precision (PR-AUC);
- validation confusion matrices and ROC / precision-recall curves;
- training-versus-cross-validation generalization checks;
- Logistic Regression coefficient analysis;
- false-positive and false-negative summaries;
- saved validation predictions, parameters, and model artifacts.

KNN tuning uses a reproducible stratified sample of up to 8,000 records from the training partition to keep distance calculations manageable. Its final validation evaluation uses the complete validation partition, as do the other assigned models.

## Running the notebook

Run the notebook from the cloned repository. The shared helper is maintained once in `src/modeling_utils.py`; do not create separate copies of this file in individual notebook folders.

Before starting:
1. Install dependencies from the repository's `requirements.txt`.
2. Run `notebooks/Part1.ipynb` and confirm that `data/hotel_bookings_feature_engineered.csv` exists.
3. Read `notebooks/PART2_SHARED_PROTOCOL.md`.
4. Run this notebook from top to bottom.

On its first successful run, the notebook creates the shared split artifacts in `results/`. Commit `split_indices.csv` and `split_manifest.json` so the other team members can reuse the exact same split.

The notebook uses the training and validation partitions only. The test partition remains untouched until the team has chosen its final model.

## Output location

Generated tables, plots, predictions, experiment metadata, and validation-stage model files are written to the repository's `results/` and `models/` directories. See the README files in those directories for details.

## Bolegenova Ayaulym

**Notebook:** [02_decision_tree_random_forest.ipynb](02_decision_tree_random_forest.ipynb)

Decision Tree and Random Forest: tuning, validation metrics, confusion matrices, overfitting check, feature importance and error analysis. Outputs in `results/` start with `ayaulym_`. The first run takes about 15 minutes on one CPU core.
