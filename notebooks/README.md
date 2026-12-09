# Notebooks

This directory contains the analysis notebooks and the shared workflow for the project.

## Execution order

1. Open and run [Part1.ipynb](Part1.ipynb) from top to bottom. It loads the original CSV, performs the data preparation and analysis, and saves `data/hotel_bookings_feature_engineered.csv`.
2. Read [PART2_SHARED_PROTOCOL.md](PART2_SHARED_PROTOCOL.md). It defines the target, excluded columns, preprocessing rules, split, evaluation metrics, and test-set policy.
3. Open the notebooks in [part2/](part2/) and run them using the same feature-engineered file and shared split artifacts.

## Part 2 contributions

| Team member | Assigned models |
|---|---|
| Serekbol Aksunkar | Dummy baseline, Logistic Regression, K-Nearest Neighbors |
| Bolegenova Ayaulym | Decision Tree, Random Forest |
| Kairzhan Tomiris | Gradient Boosting, Linear SVM |

Each notebook should save its validation metrics, selected hyperparameters, predictions, and relevant model-analysis outputs in the root `results/` directory. The team selects one final model only after the validation comparisons are complete.
