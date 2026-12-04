import pandas as pd

from src.evaluate import mae, rmse, time_split


def test_mae_and_rmse():
    actual = [10, 20, 30]
    predicted = [12, 18, 30]  # errors: 2, 2, 0
    assert mae(actual, predicted) == 4 / 3
    assert round(rmse(actual, predicted), 4) == round((8 / 3) ** 0.5, 4)


def test_time_split_keeps_date_order():
    df = pd.DataFrame({"sales": range(100)})
    train, valid, test = time_split(df, horizon=14)

    assert len(valid) == 14 and len(test) == 14
    assert len(train) + len(valid) + len(test) == 100
    # Every train row comes before validation, and validation before test
    assert train.index.max() < valid.index.min()
    assert valid.index.max() < test.index.min()
