import numpy as np

from anomaly_detection import IsolationForest, KMeansIsolationForest


def test_isolation_forest_fit_score_predict() -> None:
    rng = np.random.RandomState(7)
    normal = rng.normal(loc=0.0, scale=0.3, size=(30, 2))
    anomalies = np.array([[3.0, 3.0], [-3.0, -3.0]])
    X = np.vstack([normal, anomalies])

    model = IsolationForest(ensemble_size=5, random_state=11)
    model.fit(X, subsample_size=16, contamination=0.1)

    scores = model.scores(X)
    predictions = model.predict(X)

    assert scores.shape == (32,)
    assert predictions.shape == (32,)
    assert set(np.unique(predictions)).issubset({0, 1})


def test_kmeans_isolation_forest_fit_score_predict() -> None:
    rng = np.random.RandomState(13)
    normal = rng.normal(loc=0.0, scale=0.3, size=(30, 2))
    anomalies = np.array([[3.0, 3.0], [-3.0, -3.0]])
    X = np.vstack([normal, anomalies])

    model = KMeansIsolationForest(ensemble_size=3, random_state=17)
    model.fit(X, subsample_size=16, contamination=0.1)

    scores = model.scores(X)
    predictions = model.predict(X)

    assert scores.shape == (32,)
    assert predictions.shape == (32,)
    assert set(np.unique(predictions)).issubset({0, 1})
