"""Create model features from the daily sales table."""

HORIZON = 14  # we forecast 14 days ahead

FEATURES = [
    "dayofweek", "month", "day", "weekofyear", "is_weekend",
    "onpromotion", "is_holiday",
    "lag_14", "lag_21", "lag_28", "rolling_mean_7",
]


def add_features(daily):
    """Add calendar and past-sales features. Input must be sorted by date."""
    df = daily.copy()

    # Calendar features
    df["dayofweek"] = df["date"].dt.dayofweek
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["weekofyear"] = df["date"].dt.isocalendar().week.astype(int)
    df["is_weekend"] = (df["dayofweek"] >= 5).astype(int)

    # Past sales. Use only values at least 14 days old, because when we
    # forecast 14 days ahead we do not know the sales of the last 13 days.
    df["lag_14"] = df["sales"].shift(14)
    df["lag_21"] = df["sales"].shift(21)
    df["lag_28"] = df["sales"].shift(28)
    df["rolling_mean_7"] = df["sales"].shift(HORIZON).rolling(7).mean()

    return df
