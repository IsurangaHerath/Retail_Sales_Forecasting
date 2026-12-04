import pandas as pd

from src.features import FEATURES, add_features


def make_data(n=60):
    return pd.DataFrame({
        "date": pd.date_range("2017-01-01", periods=n, freq="D"),
        "sales": [float(i) for i in range(n)],
        "onpromotion": 0,
        "is_holiday": 0,
    })


def test_all_features_created():
    df = add_features(make_data())
    for col in FEATURES:
        assert col in df.columns


def test_lag_values():
    df = add_features(make_data())
    # On day 40, lag_14 must be the sales of day 26
    assert df.loc[40, "lag_14"] == 26.0
    assert df.loc[40, "lag_28"] == 12.0
    # rolling_mean_7 on day 40 = mean of days 20..26
    assert df.loc[40, "rolling_mean_7"] == sum(range(20, 27)) / 7


def test_no_leakage_from_last_13_days():
    data = make_data()
    before = add_features(data)

    # Change sales of the 13 days before day 40 (and day 40 itself)
    changed = data.copy()
    changed.loc[27:40, "sales"] = 999999.0
    after = add_features(changed)

    # Features on day 40 must not change: they only use data 14+ days old
    sales_features = ["lag_14", "lag_21", "lag_28", "rolling_mean_7"]
    assert before.loc[40, sales_features].equals(after.loc[40, sales_features])
