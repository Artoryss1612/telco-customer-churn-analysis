"""Reproducible Telco split and preprocessing for notebooks 03 through 05."""

import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler


def split_customers(customers):
    """Keep the original row index for checking split membership."""
    assert customers["customerID"].is_unique
    assert customers["Churn"].isin(["Yes", "No"]).all()
    features = customers.drop(columns=["customerID", "Churn"])
    target = customers["Churn"].eq("Yes").astype(int)
    return train_test_split(
        features, target, test_size=0.2, stratify=target, random_state=42
    )


def add_features(rows):
    """Compute each customer's features using that row alone."""
    result = rows.copy()
    result["tenure_group"] = pd.cut(
        rows["tenure"], [-1, 12, 24, 48, float("inf")],
        labels=["0-12", "13-24", "25-48", "49+"],
    )
    # Only explicit Yes counts. This excludes 'No internet service' and similar values.
    yes_services = [
        "PhoneService", "MultipleLines", "OnlineSecurity", "OnlineBackup",
        "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies",
    ]
    active = rows[yes_services].eq("Yes").sum(axis=1)
    has_internet = rows["InternetService"].isin(["DSL", "Fiber optic"])
    result["service_count"] = active + has_internet.astype(int)
    return result


def make_preprocessor():
    """Return an unfitted pipeline so each training fold learns its own settings."""
    columns = ColumnTransformer([
        ("scale", StandardScaler(), ["tenure", "MonthlyCharges", "TotalCharges", "service_count"]),
        ("binary", "passthrough", ["SeniorCitizen"]),
        ("category", OneHotEncoder(handle_unknown="ignore", sparse_output=False),
         make_column_selector(dtype_exclude="number")),
    ])
    return Pipeline([
        ("derive", FunctionTransformer(add_features)),
        ("columns", columns),
    ])
