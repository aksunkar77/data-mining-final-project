# Part 2 — Shared Modeling Protocol

This document defines the common experimental setup for all three team members. Following the same protocol keeps the comparisons fair and prevents data leakage.

## Dataset and target

- **Project:** Hotel Booking Cancellation Prediction
- **Dataset:** [Hotel Booking Demand — Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- **Modeling input:** `data/hotel_bookings_feature_engineered.csv`
- **Target:** `is_canceled` (`1` = canceled, `0` = not canceled)

Run `notebooks/Part1.ipynb` from top to bottom before starting Part 2. All members must use the same feature-engineered CSV, with identical row order.

## Shared train, validation, and test partitions

The project uses a stratified split with random state `42`:

- Training: 70%
- Validation: 15%
- Test: 15%

The first successful run of [Serekbol's Part 2 A notebook](part2/Serekbol_Part2_A.ipynb) creates:

- `results/split_indices.csv`
- `results/split_manifest.json`

Commit both files together. Ayaulym and Tomiris must use these exact files. The shared helper checks the feature-engineered dataset fingerprint and row order. If the current data do not match the saved split, the helper stops rather than creating a different split silently.

## Predictor and preprocessing rules

Use `prepare_features_and_target()` from `src/modeling_utils.py` to define the predictors and target consistently.

Exclude:
- `is_canceled`, because it is the target;
- `reservation_status` and `reservation_status_date`, because they reveal the final reservation outcome;
- `agent`, `company`, `booking_id`, and `id`, because they are identifier-like fields.

Use median imputation for numeric features and most-frequent imputation followed by `OneHotEncoder(handle_unknown="ignore")` for categorical features. Standardization is used for Logistic Regression, KNN, and SVM. Tree-based models generally do not require scaling.

Fit imputers, encoders, scalers, feature selectors, and any resampling method only within the training folds. Put learned preprocessing inside a scikit-learn pipeline.

## Model fitting and evaluation

Use the training partition for model fitting and cross-validation. Use the validation partition for model comparison and model-selection decisions. Report:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC (Average Precision)
- Confusion matrix

Tune important hyperparameters without using the test partition. Check generalization by comparing training-fold and cross-validation scores, and by reviewing validation performance.

Assess class imbalance using the actual class counts. Do not apply SMOTE unless the team demonstrates that it is necessary. Any resampling must occur within the training pipeline and must never be applied to validation or test data.

For computationally expensive KNN tuning, a reproducible stratified sample may be taken from the training partition. The final validation evaluation should use the complete shared validation partition.

## Final test evaluation

Keep the test partition untouched until all validation results have been submitted and the team has selected one final model.

1. Freeze the selected model and its hyperparameters.
2. Refit the selected pipeline on the combined training and validation data.
3. Evaluate it once on the test partition.
4. Report the final test metrics and confusion matrix.

Do not use test results to change features, thresholds, hyperparameters, or the selected model.

## Individual result files

Save model-specific files with the contributor's name in each filename. Each member should provide validation metrics, selected hyperparameters, confusion matrices, validation predictions, generalization checks, and interpretation.

The combined comparison and final test results are prepared after the three individual model contributions are available.
