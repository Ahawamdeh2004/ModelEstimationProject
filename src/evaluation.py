import numpy as np
import pandas as pd
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)

def evaluate_predictions(y_true, y_pred, model_name, split="validation"):
    """Score one or both targets in the supplied row and column order."""
    if not isinstance(y_true, pd.DataFrame):
        raise TypeError("y_true must be a DataFrame with target column names.")

    if split not in {"validation", "test"}:
        raise ValueError("split must be validation or test.")

    if not y_true.columns.is_unique:
        raise ValueError("Target column names must be unique.")

    if not set(y_true.columns).issubset({"Y1", "Y2"}):
        raise ValueError("Target columns must be Y1 and/or Y2.")

    if isinstance(y_pred, pd.DataFrame):
        if not y_pred.index.equals(y_true.index):
            raise ValueError("Prediction row indices do not match.")
        if not y_pred.columns.equals(y_true.columns):
            raise ValueError("Prediction target columns do not match.")

    actual = y_true.to_numpy(dtype=float)
    predicted = np.asarray(y_pred, dtype=float)

    if predicted.ndim == 1:
        predicted = predicted.reshape(-1, 1)

    if predicted.shape != actual.shape:
        raise ValueError("Prediction shape does not match target shape.")

    if len(actual) < 2:
        raise ValueError("At least two observations are required.")

    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("Targets and predictions must be finite.")

    rows = []
    for i, target in enumerate(y_true.columns):
        rows.append({
            "model": model_name,
            "split": split,
            "target": target,
            "n_samples": len(actual),
            "MAE": mean_absolute_error(actual[:, i], predicted[:, i]),
            "RMSE": np.sqrt(
                mean_squared_error(actual[:, i], predicted[:, i])
            ),
            "R2": r2_score(actual[:, i], predicted[:, i]),
        })

    return pd.DataFrame(rows)
