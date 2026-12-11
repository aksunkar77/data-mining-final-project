# Part 1 — Executed Results

These outputs were generated from the uploaded Hotel Booking Demand CSV using the Part 1 analysis workflow and random_state=42.

## Dataset and preprocessing

- Raw data: 119,390 rows × 32 columns.
- Exact duplicate rows removed: 31,994.
- Processed data: 87,396 rows × 37 columns.
- Remaining missing values after documented treatment: 0.
- Negative ADR records: 1; zero-guest records: 166; zero-night records: 651.
- Feature-engineered data: 87,396 rows × 40 columns.

## Main descriptive observations

- Overall cancellation rate: 27.49%.
- Highest cancellation rate by hotel type: City Hotel (30.04%).
- Median lead time: canceled=80.0 days; not canceled=38.0 days.
- Highest cancellation-rate arrival month: August (32.18%); lowest: November (21.10%).
- Median total stay nights: canceled=3.0; not canceled=3.0.
- Average special requests: canceled=0.536; not canceled=0.760.

## Statistical tests

- Mann–Whitney U test (lead_time by cancellation): U=984,016,409, p-value reported as 0; alpha=0.05.
- Chi-square test (hotel type vs cancellation): χ²=447.664, df=1, p-value=2.32588e-99; alpha=0.05.

The tests indicate statistically detectable distribution difference/association; they do not establish causality. A p-value shown as 0.0 is below floating-point display precision, not literally zero.

## Feature engineering and exploratory ranking

Created features: is_family_booking, weekend_night_share, has_special_request.

The mutual-information ranking uses a reproducible sample of 30,000 rows. Top five:

| feature                     |   mutual_information |
|:----------------------------|---------------------:|
| lead_time                   |            0.0379922 |
| adr                         |            0.0361339 |
| required_car_parking_spaces |            0.0242863 |
| market_segment              |            0.0241402 |
| country                     |            0.0218578 |

## PCA suitability

- Numeric predictors assessed: 25.
- Components needed to reach at least 90% cumulative explained variance: 15.

PCA is exploratory only; the Part 2 modeling pipeline should fit transformations on training folds only.

## Files

- PNG visualizations: missing values, target distribution, hotel/lead-time/deposit/month cancellation patterns, ADR distribution, median stay, mutual information, PCA.
- CSV outputs: structural summary, descriptive statistics, missingness, duplicates, outlier report, statistical tests, engineered feature summaries, MI ranking, and PCA explained variance.
- Feature-engineered dataset: `hotel_bookings_feature_engineered.csv.gz` (gzip-compressed CSV; decompress before loading if needed).
- JSON: machine-readable run summary and file hash manifest.

## Reproducibility

Random seed: 42. The input CSV is not duplicated into this results directory. The file `hotel_bookings_feature_engineered.csv` is the processed output used by the group's later stage.
