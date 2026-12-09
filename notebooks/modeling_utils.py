"""Shared utilities for reproducible Part 2 hotel-booking classification."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
TARGET_COLUMN = "is_canceled"
LEAKAGE_COLUMNS = ["reservation_status", "reservation_status_date"]
IDENTIFIER_COLUMNS = ["agent", "company", "booking_id", "id"]
SPLIT_FRACTIONS = {"train": 0.70, "validation": 0.15, "test": 0.15}


def prepare_features_and_target(
    dataframe: pd.DataFrame,
    target_column: str = TARGET_COLUMN,
) -> tuple[pd.DataFrame, pd.Series, list[str]]:
    """Validate the target and remove target leakage / identifier-like fields."""
    if target_column not in dataframe.columns:
        raise KeyError(f"Required target column {target_column!r} was not found.")
    if dataframe[target_column].isna().any():
        raise ValueError("The target contains missing values. Resolve this in Part 1 first.")

    y = pd.to_numeric(dataframe[target_column], errors="raise").astype("int8")
    classes = set(y.unique().tolist())
    if classes != {0, 1}:
        raise ValueError(f"Expected binary target classes {{0, 1}}, found {sorted(classes)}.")

    excluded = [
        col for col in [*LEAKAGE_COLUMNS, *IDENTIFIER_COLUMNS]
        if col in dataframe.columns
    ]
    X = dataframe.drop(columns=[target_column, *excluded]).copy()
    all_missing = X.columns[X.isna().all()].tolist()
    if all_missing:
        X = X.drop(columns=all_missing)
        excluded.extend(all_missing)

    if X.shape[1] == 0:
        raise ValueError("No predictor columns remain after excluding leakage fields.")
    forbidden = set(LEAKAGE_COLUMNS).intersection(X.columns)
    if forbidden:
        raise AssertionError(f"Target leakage columns remain in X: {sorted(forbidden)}")

    return X, y, excluded


def dataframe_fingerprint(dataframe: pd.DataFrame) -> str:
    """Stable fingerprint used to ensure every teammate uses the same row order/data."""
    hashed_rows = pd.util.hash_pandas_object(
        dataframe, index=False, categorize=True
    ).to_numpy(dtype="uint64")
    return hashlib.sha256(hashed_rows.tobytes()).hexdigest()


def ensure_shared_split(
    dataframe: pd.DataFrame,
    output_dir: str | Path,
    target_column: str = TARGET_COLUMN,
    random_state: int = RANDOM_STATE,
) -> Dict[str, np.ndarray]:
    """Create the agreed 70/15/15 stratified split once, then strictly reuse it.

    The CSV contains positional row IDs and the target value to detect accidental
    row reordering or mismatched source data. The manifest includes a fingerprint
    of the complete feature-engineered dataframe. If either file exists but does
    not match the current data, the function raises instead of silently creating
    a different split.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    indices_path = output_dir / "split_indices.csv"
    manifest_path = output_dir / "split_manifest.json"

    if target_column not in dataframe.columns:
        raise KeyError(f"Missing target column: {target_column}")
    y = pd.to_numeric(dataframe[target_column], errors="raise").astype("int8")
    if y.isna().any() or set(y.unique().tolist()) != {0, 1}:
        raise ValueError("Shared splitting requires a complete binary target (0/1).")

    fingerprint = dataframe_fingerprint(dataframe)
    expected_manifest = {
        "dataset_fingerprint": fingerprint,
        "row_count": int(len(dataframe)),
        "target_column": target_column,
        "random_state": int(random_state),
        "split_fractions": SPLIT_FRACTIONS,
        "split_method": "two-stage stratified train_test_split",
    }

    if indices_path.exists() or manifest_path.exists():
        if not indices_path.exists() or not manifest_path.exists():
            raise FileNotFoundError(
                "Only one shared split file exists. Restore both split_indices.csv and "
                "split_manifest.json from the same Git commit; do not regenerate a split."
            )
        with manifest_path.open("r", encoding="utf-8") as file:
            saved_manifest = json.load(file)
        for key in ["dataset_fingerprint", "row_count", "target_column", "random_state", "split_fractions"]:
            if saved_manifest.get(key) != expected_manifest.get(key):
                raise ValueError(
                    f"Shared split mismatch for {key!r}. All teammates must use the same "
                    "feature-engineered CSV and row order. Do not regenerate silently."
                )
        saved = pd.read_csv(indices_path)
        required = {"row_id", "split", target_column}
        if not required.issubset(saved.columns):
            raise ValueError(f"{indices_path} must contain columns {sorted(required)}.")
        expected_ids = np.arange(len(dataframe), dtype=np.int64)
        saved_ids = saved["row_id"].to_numpy(dtype=np.int64)
        if len(saved_ids) != len(expected_ids) or not np.array_equal(np.sort(saved_ids), expected_ids):
            raise ValueError("Saved split indices do not contain each dataset row exactly once.")
        actual_targets = saved.sort_values("row_id")[target_column].to_numpy(dtype=np.int8)
        if not np.array_equal(actual_targets, y.to_numpy(dtype=np.int8)):
            raise ValueError("Saved split target values do not match the current dataset order.")
        if not set(saved["split"].unique()).issubset({"train", "validation", "test"}):
            raise ValueError("Saved split file contains an unknown split label.")
        return {
            name: np.sort(saved.loc[saved["split"].eq(name), "row_id"].to_numpy(dtype=np.int64))
            for name in ["train", "validation", "test"]
        }

    all_rows = np.arange(len(dataframe), dtype=np.int64)
    train_validation_rows, test_rows = train_test_split(
        all_rows,
        test_size=SPLIT_FRACTIONS["test"],
        random_state=random_state,
        stratify=y.to_numpy(),
    )
    validation_share_of_train_validation = (
        SPLIT_FRACTIONS["validation"] /
        (SPLIT_FRACTIONS["train"] + SPLIT_FRACTIONS["validation"])
    )
    train_rows, validation_rows = train_test_split(
        train_validation_rows,
        test_size=validation_share_of_train_validation,
        random_state=random_state,
        stratify=y.iloc[train_validation_rows].to_numpy(),
    )

    split_labels = np.empty(len(dataframe), dtype=object)
    split_labels[train_rows] = "train"
    split_labels[validation_rows] = "validation"
    split_labels[test_rows] = "test"
    split_frame = pd.DataFrame({
        "row_id": all_rows,
        "split": split_labels,
        target_column: y.to_numpy(dtype=np.int8),
    })
    split_frame.to_csv(indices_path, index=False)
    with manifest_path.open("w", encoding="utf-8") as file:
        json.dump(expected_manifest, file, indent=2)

    return {
        "train": np.sort(train_rows),
        "validation": np.sort(validation_rows),
        "test": np.sort(test_rows),
    }


def make_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Build leakage-safe numeric/categorical preprocessing for LR and KNN."""
    numeric_features = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = X.select_dtypes(exclude=["number"]).columns.tolist()

    transformers = []
    if numeric_features:
        numeric_pipeline = Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ])
        transformers.append(("numeric", numeric_pipeline, numeric_features))
    if categorical_features:
        categorical_pipeline = Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ])
        transformers.append(("categorical", categorical_pipeline, categorical_features))

    if not transformers:
        raise ValueError("No numeric or categorical predictor columns are available.")
    return ColumnTransformer(
        transformers=transformers,
        remainder="drop",
        sparse_threshold=0.3,
        verbose_feature_names_out=True,
    )
