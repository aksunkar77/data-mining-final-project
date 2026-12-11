# Results and exported artifacts

This directory contains committed outputs from the project's data analysis and model experiments. Use the links below to inspect results without re-running notebooks.

## Part 1 — Data analysis and feature engineering

**[Browse Part 1 artifacts](part1/)** · **[Part 1 result guide](part1/README.md)** · **[Executed results notebook](../notebooks/Part1_Executed_Results.ipynb)**

The `part1/` folder contains 10 PNG figures, CSV summaries and statistical-test tables, a compressed feature-engineered dataset, a run summary, and a SHA-256 manifest. The analysis documents dataset structure, missing values, duplicate removal, descriptive patterns, statistical associations, engineered features, mutual-information ranking, and PCA.

## Part 2 — Model validation results

| Contributor | Comparison table | Main validation observations |
|---|---|---|
| Serekbol Aksunkar | [CSV](model_comparison_serekbol_validation.csv) | Logistic Regression ROC-AUC 0.8516; PR-AUC 0.6902 |
| Bolegenova Ayaulym | [CSV](model_comparison_ayaulym_validation.csv) | Random Forest ROC-AUC 0.8965; PR-AUC 0.7763 |
| Kairzhan Tomiris | [CSV](model_comparison_gbsvm_validation.csv) | Gradient Boosting ROC-AUC 0.8996; PR-AUC 0.7828 |

These are validation-stage comparisons, not held-out test results. Metrics across tables are directly comparable only under the shared dataset/split and evaluation protocol.

## Visual outputs

- [Validation confusion matrices](confusion_matrices/)
- [Serekbol validation metric comparison](serekbol_validation_metric_comparison.png)
- [Serekbol validation curves](serekbol_validation_curves.png)
- [Ayaulym validation curves](ayaulym_validation_curves.png)
- [Ayaulym feature importance](ayaulym_feature_importance.png)
- [Tomiris validation curves](gbsvm_validation_curves.png)
- [Gradient Boosting permutation importance](gbsvm_gb_permutation_importance.png)
- [Linear SVM coefficients](gbsvm_svm_coefficients.png)

## Shared reproducibility files

- `split_indices.csv` — row-level train, validation, and test assignments.
- `split_manifest.json` — dataset fingerprint, row count, target, seed, and split proportions.
- Contributor-specific `*_model_parameters.json` and `*_reproduction_manifest.json` files document model settings and output provenance.

## File conventions

- `.png`: visualizations and confusion matrices.
- `.csv`: metrics, predictions, analysis tables, and feature/model diagnostics.
- `.json`: parameters, split metadata, and reproducibility records.

The test split is reserved for final group evaluation. Do not describe validation metrics as test performance.
