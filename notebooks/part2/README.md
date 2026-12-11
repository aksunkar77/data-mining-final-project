# Part 2 — Classification Models

This folder contains the team's individual modeling notebooks for the Hotel Booking Cancellation Prediction project.

## Contributions

### Serekbol Aksunkar — Part 2A

**[Serekbol_Part2_A.ipynb](Serekbol_Part2_A.ipynb)**

- Majority-class DummyClassifier baseline.
- Logistic Regression with cross-validated hyperparameter tuning.
- K-Nearest Neighbors with cross-validated hyperparameter tuning.
- Class-distribution analysis and validation metrics: accuracy, precision, recall, F1-score, ROC-AUC, and Average Precision (PR-AUC).
- Confusion matrices, ROC / precision-recall curves, training-versus-validation generalization checks, coefficient analysis, and validation error summaries.

KNN hyperparameter search uses a reproducible stratified training sample to keep distance calculations manageable; the final validation evaluation uses the complete validation partition.

### Bolegenova Ayaulym — Part 2B

**[02_decision_tree_random_forest.ipynb](02_decision_tree_random_forest.ipynb)**

Decision Tree and Random Forest experiments, including cross-validation, validation comparisons, confusion matrices, overfitting checks, feature importance, permutation importance, and prediction outputs.

### Kairzhan Tomiris — Part 2C

**[tomiris_03_gradient_boosting_svm.ipynb](tomiris_03_gradient_boosting_svm.ipynb)**

Gradient Boosting and Linear SVM experiments, including cross-validation, class-weight analysis, validation metrics, confusion matrices, generalization checks, permutation importance, coefficient analysis, sensitivity analysis, and prediction outputs.

## Running the notebooks

1. Install the root project dependencies.
2. Confirm that `data/hotel_bookings_feature_engineered.csv` is present and corresponds to `results/split_manifest.json`.
3. Read [the shared protocol](../PART2_SHARED_PROTOCOL.md).
4. Run the selected notebook from top to bottom.

The shared split is validated rather than silently regenerated. Restore the committed `results/split_indices.csv` and `results/split_manifest.json` together if either is missing or inconsistent.

## Outputs

All exported tables, plots, predictions, parameters, and confusion matrices are saved under the root `results/` directory. Files are prefixed by contributor/model family where appropriate. See [results/README.md](../../results/README.md).

## Evaluation policy

The notebooks use training data for fitting and cross-validation, and validation data for model comparison. The test partition is reserved for one final evaluation after the team has selected its model. Validation results must not be presented as final test performance.
