import pandas as pd

from src.preprocessing import make_daily_sales


def test_make_daily_sales():
    # Small fake data: 2 stores on 1 Jan, nothing on 2 Jan, 1 store on 3 Jan
    train = pd.DataFrame({
        "date": ["2017-01-01", "2017-01-01", "2017-01-03"],
        "sales": [10.0, 5.0, 7.0],
        "onpromotion": [1, 2, 0],
    })
    holidays = pd.DataFrame({
        "date": ["2017-01-01", "2017-01-03"],
        "type": ["Holiday", "Holiday"],
        "locale": ["National", "Local"],
        "transferred": [False, False],
    })

    daily = make_daily_sales(train, holidays)

    assert list(daily["sales"]) == [15.0, 0.0, 7.0]  # summed, missing day = 0
    assert list(daily["onpromotion"]) == [3, 0, 0]
    assert list(daily["is_holiday"]) == [1, 0, 0]    # only national holiday
