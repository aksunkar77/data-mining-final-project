# Part 2 A — Serekbol Aksunkar

This folder contains Serekbol's individual modeling contribution to the Hotel Booking Cancellation Prediction project.

## Scope

The assigned models are:
1. Majority-class DummyClassifier baseline.
2. Logistic Regression, tuned with stratified cross-validation.
3. K-Nearest Neighbors (KNN), tuned with stratified cross-validation.

The other team members are responsible for Decision Tree, Random Forest, Gradient Boosting, and Linear SVM. The six classification algorithms will be compared together before the group chooses its final model.

## Input data

Run `notebooks/Part1.ipynb` from top to bottom. It must create:

`data/hotel_bookings_feature_engineered.csv`

The notebook uses the shared utility in `src/modeling_utils.py`. Keep this Part2 A folder inside the repository root so that the notebook can locate the helper and the data folder.

## Method

The notebook uses the shared stratified 70% training / 15% validation / 15% test split with random state 42. Preprocessing is fitted inside scikit-learn pipelines and cross-validation uses the training partition only. Logistic Regression compares regularization strengths and class weights. KNN uses a reproducible sample of up to 8,000 training rows for its tuning search because distance-based learning is computationally expensive. All three assigned models are evaluated on the same complete validation partition.

The reported measures are accuracy, precision, recall, F1-score, ROC-AUC, Average Precision (PR-AUC), and confusion matrices. The notebook also saves overfitting/generalization results, Logistic Regression coefficients, and row-level validation predictions for error analysis.

## Run order

1. Install pandas, NumPy, Matplotlib, seaborn, scikit-learn, SciPy, and joblib.
2. Run Part 1 and confirm that the feature-engineered CSV exists.
3. Open `Part2 A/Serekbol_Part2_A.ipynb` from the repository root or this folder.
4. Run all cells from top to bottom.
5. After the first successful run, commit `results/split_indices.csv` and `results/split_manifest.json`. Ayaulym and Tomiris must reuse those exact files.
6. Share the validation result files with the group.

## Evaluation boundary

The test partition is not used for tuning, model comparison, or individual model selection in this notebook. After all members' validation results are combined, the group will select one final model, refit it on the training and validation data, and evaluate it once on the reserved test data.
