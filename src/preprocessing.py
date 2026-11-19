from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC_FEATURES = ["X1", "X3", "X4", "X5", "X7"]
CATEGORICAL_FEATURES = ["X6", "X8"]

def make_preprocessor():
    """Return a fresh preprocessor; fit only on the training partition."""
    return ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), NUMERIC_FEATURES),
            ("categorical", OneHotEncoder(
                drop="first",
                handle_unknown="error",
                sparse_output=False
            ), CATEGORICAL_FEATURES)
        ],
        remainder="drop",
        verbose_feature_names_out=False
    )
