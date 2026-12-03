"""Turn the raw Kaggle data into one simple daily sales table."""

import pandas as pd


def make_daily_sales(train, holidays):
    """Return total sales per day with a promotion count and a holiday flag."""
    train = train.copy()
    train["date"] = pd.to_datetime(train["date"])

    # Add up sales and promotions of all stores and families for each day
    daily = train.groupby("date")[["sales", "onpromotion"]].sum()

    # Add missing days (stores are closed on 25 December) with 0 sales
    all_days = pd.date_range(daily.index.min(), daily.index.max(), freq="D")
    daily = daily.reindex(all_days, fill_value=0)
    daily.index.name = "date"

    # Mark national holidays (skip moved holidays and extra work days)
    holidays = holidays.copy()
    holidays["date"] = pd.to_datetime(holidays["date"])
    national = holidays[
        (holidays["locale"] == "National")
        & (holidays["transferred"] == False)  # noqa: E712
        & (holidays["type"] != "Work Day")
    ]
    daily["is_holiday"] = daily.index.isin(national["date"]).astype(int)

    return daily.reset_index()


if __name__ == "__main__":
    # Run with: python -m src.preprocessing
    from src.data_loader import load_csv

    daily = make_daily_sales(load_csv("train"), load_csv("holidays"))
    daily.to_csv("data/processed/daily_sales.csv", index=False)
    print("Saved data/processed/daily_sales.csv with", len(daily), "rows")
