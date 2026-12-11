# Part 1 — Executed analysis and results

This folder contains the exported outputs of the Part 1 Hotel Booking Demand analysis. Figures and tables are committed so the results can be reviewed directly on GitHub without executing the notebook.

## Dataset and preprocessing summary

| Check | Recorded result |
|---|---:|
| Raw dataset | 119,390 rows × 32 columns |
| Exact duplicate rows removed | 31,994 |
| Processed dataset | 87,396 rows × 37 columns |
| Feature-engineered dataset | 87,396 rows × 40 columns |
| Remaining missing values after treatment | 0 |
| Negative ADR records flagged | 1 |
| Zero-guest records flagged | 166 |
| Zero-night records flagged | 651 |

## Exploratory findings

- Overall booking cancellation rate: **27.49%**.
- City Hotel cancellation rate: **30.04%**.
- Median lead time: **80 days** for canceled bookings and **38 days** for non-canceled bookings.
- Highest cancellation-rate arrival month: **August (32.18%)**; lowest: **November (21.10%)**.
- Median stay length: **3 nights** for both cancellation groups.
- Average special requests: **0.536** for canceled bookings and **0.760** for non-canceled bookings.

## Statistical analysis

- Mann–Whitney U test for lead time by cancellation: U = 984,016,409; the computed p-value is below floating-point display precision (shown as 0.0).
- Chi-square test for hotel type and cancellation: χ² = 447.664, df = 1, p = 2.33 × 10⁻⁹⁹.

These results indicate statistical differences/associations in this dataset; they do not demonstrate causation. A p-value displayed as 0.0 should be interpreted as below display precision, not literally zero.

## Feature engineering and dimensionality analysis

The workflow creates `is_family_booking`, `weekend_night_share`, and `has_special_request`. Mutual information is estimated on a reproducible 30,000-row sample. The top-ranked features are lead_time (0.03799), adr (0.03613), required_car_parking_spaces (0.02429), market_segment (0.02414), and country (0.02186). In the exploratory PCA analysis, 15 components are needed to reach at least 90% cumulative explained variance across 25 numeric predictors.

## Visual gallery

| Figure | Preview |
|---|---|
| Missing values | ![Missing values](01_missing_values.png) |
| Target class distribution | ![Class distribution](02_class_distribution.png) |
| Cancellation by hotel type | ![Cancellation by hotel](03_cancellation_by_hotel.png) |
| Cancellation by lead time | ![Cancellation by lead time](04_cancellation_by_lead_time.png) |
| Cancellation by deposit type | ![Cancellation by deposit](05_cancellation_by_deposit_type.png) |
| Cancellation by arrival month | ![Cancellation by month](06_cancellation_by_arrival_month.png) |
| ADR distribution | ![ADR distribution](07_adr_distribution_by_cancellation.png) |
| Median stay length | ![Median stay length](08_median_stay_length.png) |
| Top mutual-information features | ![Mutual information](09_mutual_information_top20.png) |
| PCA cumulative explained variance | ![PCA explained variance](10_pca_cumulative_explained_variance.png) |

## Data tables and supporting files

- `dataset_structure.csv`, `descriptive_statistics.csv`
- `missing_values_before.csv`, `missing_values_after.csv`, `duplicate_summary.csv`, `iqr_outlier_report.csv`
- `statistical_tests.csv`, `hotel_cancellation_contingency.csv`, `hotel_cancellation_expected_counts.csv`
- `engineered_features_summary.csv`, `engineered_features_preview.csv`, `engineered_feature_cancellation_rates.csv`
- `class_distribution.csv`, `mutual_information_feature_ranking.csv`, `pca_explained_variance.csv`
- `eda_conclusions.txt`, `run_summary.json`, `manifest.json`
- `hotel_bookings_feature_engineered.csv.gz` — compressed, downloadable feature-engineered data.

Random state: **42**. The manifest records output file sizes and SHA-256 hashes for integrity checks.
