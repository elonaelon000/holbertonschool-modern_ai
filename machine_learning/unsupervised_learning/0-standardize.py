#!/usr/bin/env python3
"""Feature standardization using Scikit-learn."""

from sklearn import preprocessing


def Standardize(X):
    """Standardize the features of the input data."""
    scaler = preprocessing.StandardScaler()
    return scaler.fit_transform(X)
