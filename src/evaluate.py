"""Simple helpers to split the data by time and score forecasts."""

import numpy as np


def time_split(df, horizon=14):
    """Split by date order: train, validation (next 14 days), test (last 14 days)."""
    train = df.iloc[:-2 * horizon]
    valid = df.iloc[-2 * horizon:-horizon]
    test = df.iloc[-horizon:]
    return train, valid, test


def mae(actual, predicted):
    """Mean Absolute Error: average size of the mistakes."""
    return np.mean(np.abs(np.array(actual) - np.array(predicted)))


def rmse(actual, predicted):
    """Root Mean Squared Error: like MAE but punishes big mistakes more."""
    return np.sqrt(np.mean((np.array(actual) - np.array(predicted)) ** 2))
