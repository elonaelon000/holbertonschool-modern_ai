#!/usr/bin/env python3
"""Evaluate different numbers of clusters for K-Means."""

from sklearn import metrics
K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Calculate inertia and silhouette scores for each k."""
    ks = []
    inertia_values = []
    silhouette_values = []

    for k in range(2, max_clusters + 1):
        model = K_Means(X, k, random_state)

        ks.append(k)
        inertia_values.append(model.inertia_)

        score = metrics.silhouette_score(X, model.labels_)
        silhouette_values.append(score)

    return ks, inertia_values, silhouette_values
