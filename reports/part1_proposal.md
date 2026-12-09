# Part 1 — Project Proposal and Data Analysis

## Project title
Hotel Booking Cancellation Prediction

## Project type
Binary classification. The target variable is `is_canceled` (1 = canceled, 0 = not canceled).

## Team
- Serekbol Aksunkar
- Bolegenova Ayaulym
- Kairzhan Tomiris

## 1. Problem Definition

### Problem and importance
Hotel booking cancellations make it difficult for hotels to forecast occupancy, allocate rooms and staff, and manage revenue. A cancellation prediction model can help hotel managers identify reservations with a higher cancellation risk and make better-informed operational decisions. Predictions should support planning rather than be treated as certain outcomes.

### Project objectives
1. Explore the Hotel Booking Demand dataset and assess its quality.
2. Clean and prepare booking records using documented, reproducible decisions.
3. Explore relationships between booking characteristics and cancellation.
4. Create meaningful features and select useful predictors.
5. Build and compare classification models in Part 2.
6. Evaluate model performance using appropriate classification metrics and discuss limitations.

### Research questions
1. Which booking characteristics are associated with a higher cancellation rate?
2. Does the cancellation rate differ between City Hotel and Resort Hotel bookings?
3. How are lead time, deposit type, previous cancellations and special requests related to cancellation?
4. How accurately can classification models predict whether a booking will be canceled using information available at prediction time?

### Why this dataset is appropriate
The Kaggle Hotel Booking Demand dataset contains hotel reservation records and booking-related attributes, with a binary cancellation outcome. The dataset is suitable for a classification task and is large enough for exploratory analysis and model comparison. The notebook will verify the downloaded file's exact row count, column count, data types, missing values and class distribution before analysis.

## 2. Dataset Description

- **Source:** [Hotel Booking Demand — Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- **Expected file:** `hotel_bookings.csv`
- **Published dataset description:** 119,390 records and 32 columns (including the target). These counts will be checked against the actual CSV in the notebook.
- **Target:** `is_canceled` (binary: 1 = canceled, 0 = not canceled).
- **Feature types:** numerical counts and measurements; categorical booking, hotel and customer attributes; binary indicators; and date-related fields. The notebook prints the actual pandas data types and class distribution.
- **Missing values:** the notebook calculates missing-value counts and percentages for every column. No missing-value totals are assumed in this report.

## 3. Data Preprocessing Plan

All decisions will be checked against the actual dataset and documented in the notebook.

1. **Duplicate removal:** identify exact duplicate rows and remove them; report the number removed.
2. **Missing values:** inspect missingness by column. Use explicit, documented imputations: numeric count fields such as `children` may be filled with 0 only where that interpretation is reasonable; categorical fields such as `country` may use an `Unknown` category; missing `agent` and `company` identifiers will be represented as a separate missing/none category rather than treated as continuous measurements.
3. **Outliers:** use descriptive statistics, boxplots and the IQR rule to flag potential outliers. Do not automatically delete valid large bookings or long lead times. Investigate impossible values (for example, negative ADR) separately and report any removal or correction.
4. **Categorical encoding:** treat identifier-like fields (such as agent and company) as categorical, not continuous. Apply one-hot encoding to categorical predictors for modeling.
5. **Scaling:** standardize numerical predictors for scale-sensitive models. Fit scaling only on training data using a pipeline to avoid data leakage.
6. **Variable transformation:** derive date-based fields such as arrival month/season and total guests where valid. Exclude post-outcome fields such as `reservation_status` and `reservation_status_date` from predictors because they reveal the final booking outcome and would cause target leakage.
7. **Aggregation or sampling:** retain the full dataset unless runtime or a justified analysis requirement makes sampling necessary. If sampling is used, document the method and random seed.

### Reproducibility and leakage prevention
The notebook sets a random seed where relevant, prints the data checks and preprocessing outcomes, and saves a cleaned analytical dataset. For modeling, train/test splitting and fitted transformations must be performed without using test-set information.

## Current status
This proposal and preprocessing workflow are prepared. Dataset-specific missing-value, duplicate, outlier and class-distribution results must be generated by running the notebook against the downloaded CSV; they are intentionally not invented here.
