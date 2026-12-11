# Notebooks

This directory contains the analysis notebooks and the shared modeling protocol.

## Recommended review order

1. **[Part1_Executed_Results.ipynb](Part1_Executed_Results.ipynb)** — review the saved Part 1 execution outputs and findings.
2. **[Part1.ipynb](Part1.ipynb)** — inspect the complete preprocessing, EDA, statistical analysis, and feature-engineering workflow.
3. **[PART2_SHARED_PROTOCOL.md](PART2_SHARED_PROTOCOL.md)** — understand the target, excluded leakage fields, preprocessing rules, shared split, metrics, and test-set policy.
4. Review the team notebooks in [part2/](part2/).

## Part 2 contributions

| Team member | Assigned models | Notebook |
|---|---|---|
| Serekbol Aksunkar | Dummy baseline, Logistic Regression, K-Nearest Neighbors | [Serekbol Part 2A](part2/Serekbol_Part2_A.ipynb) |
| Bolegenova Ayaulym | Decision Tree, Random Forest | [Ayaulym Part 2B](part2/02_decision_tree_random_forest.ipynb) |
| Kairzhan Tomiris | Gradient Boosting, Linear SVM | [Tomiris Part 2C](part2/tomiris_03_gradient_boosting_svm.ipynb) |

Each notebook exports validation metrics, model parameters, predictions, and relevant analysis figures/tables into the root `results/` directory. Shared split files are committed so the team can reuse the same row assignments and dataset fingerprint.

## Running locally

1. Install dependencies from `requirements.txt` in the repository root.
2. Ensure the original and feature-engineered CSV files are available under `data/`.
3. Read the shared protocol before running Part 2 notebooks.
4. Execute notebooks from top to bottom in the documented order.

Do not tune or select models using the test partition. See the root README for setup instructions and [results/README.md](../results/README.md) for the output index.
