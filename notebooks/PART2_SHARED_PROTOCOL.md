# Part 2 — Shared Modeling Protocol

This file defines the common experimental setup for all three team members. It is intended to prevent inconsistent preprocessing, different data splits, and test-set leakage.

## 1. Dataset

- Project: **Hotel Booking Cancellation Prediction**
- Dataset: [Hotel Booking Demand — Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- Required modeling input: \`data/hotel_bookings_feature_engineered.csv\`
- Target: \`is_canceled\` (\`1\` = canceled, \`0\` = not canceled)

Run \`notebooks/Part1.ipynb\` from top to bottom before starting Part 2. All three members must use the same feature-engineered CSV with identical rows and row order. Do not run Part 2 on the raw CSV.

## 2. Common split

- Training: 70%
- Validation: 15%
- Test: 15%
- Stratification: \`is_canceled\`
- Random state: \`42\`

Serekbol's notebook creates these files on the first successful run:

- \`results/split_indices.csv\`
- \`results/split_manifest.json\`

Commit both files together. Ayaulym and Tomiris must download these exact files and use the same helper in \`src/modeling_utils.py\`. The helper verifies the dataset fingerprint and row order. It stops if the dataset differs; do not delete the split files just to bypass that check.

## 3. Common feature and leakage rules

Use \`prepare_features_and_target()\` from \`src/modeling_utils.py\` so that every member gets the same target and predictor columns.

Always exclude:

- \`is_canceled\` from predictors (it is the target).
- \`reservation_status\` and \`reservation_status_date\` (target leakage).
- \`agent\`, \`company\`, \`booking_id\`, and \`id\` (identifier-like fields).

Do not fit imputers, encoders, scalers, feature selectors, or resampling methods on the complete dataset. Put learned preprocessing inside a scikit-learn pipeline so it is fitted only on training folds.

For numeric predictors, use median imputation. For categorical predictors, use most-frequent imputation and \`OneHotEncoder(handle_unknown="ignore")\`. Standardization is appropriate for Logistic Regression, KNN, and SVM. It is not generally required for Decision Trees or Random Forests.

## 4. Evaluation and tuning

Use the training split for fitting and cross-validation. Use the validation split to compare the models and make model-selection decisions. Report at least:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC (Average Precision)
- Confusion matrix

Tune important hyperparameters without using the test split. Check overfitting using training-fold versus cross-validation scores and/or a clearly defined train-validation comparison. Explain the effect of class imbalance using the actual class counts. Do not apply SMOTE unless the team first demonstrates that it is necessary; any resampling must occur inside the training pipeline and never on validation/test data.

## 5. Test-set rule

The test split must remain untouched until all members have submitted their validation results and the team has selected one final model. Then:

1. Freeze the selected model and its hyperparameters.
2. Refit the selected pipeline on the combined training + validation data.
3. Evaluate it once on the test split.
4. Report the final test metrics and confusion matrix.

Do not use test-set results to change features, thresholds, hyperparameters, or the selected model.

## 6. Member outputs

Each member should save their own outputs rather than overwriting another member's files:

- Validation model comparison CSV
- Hyperparameters and experimental settings JSON
- Confusion matrices
- Validation predictions for error analysis
- Overfitting/generalization check
- Relevant interpretation and limitations

Suggested names:

- Serekbol: \`model_comparison_serekbol_validation.csv\`, \`serekbol_model_parameters.json\`, \`serekbol_overfitting_check.csv\`, \`serekbol_validation_predictions.csv\`
- Ayaulym: corresponding files with \`ayaulym\` in the names
- Tomiris: corresponding files with \`tomiris\` in the names

The combined comparison table and final test results should be created only after all three members' results are available.
