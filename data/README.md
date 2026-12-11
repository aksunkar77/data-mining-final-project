# Dataset

The project uses the **Hotel Booking Demand** dataset from [Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).

## Files in this repository

- `hotel_bookings.csv` — original source dataset.
- `hotel_bookings_feature_engineered.csv` — processed dataset used by the Part 2 modeling notebooks.

The checked-in files make the analysis reviewable from a clean clone. The Part 1 results folder also contains a compressed copy of the feature-engineered dataset (`results/part1/hotel_bookings_feature_engineered.csv.gz`) for archival and download convenience.

## Recreate the processed dataset

Run `notebooks/Part1.ipynb` from top to bottom in an environment with the dependencies from the root `requirements.txt` installed. Review `results/part1/README.md` for the recorded data-quality and feature-engineering summary.

## Reproducibility note

Part 2 uses the committed `results/split_indices.csv` and `results/split_manifest.json`. The shared utility checks the dataset fingerprint, row order, and target values before reusing the split. Do not regenerate the split independently for individual model notebooks.
