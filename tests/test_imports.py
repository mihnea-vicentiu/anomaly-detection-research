from anomaly_detection import (
    IsolationForest,
    IsolationTree,
    IsolationTreeNode,
    KMeansIsolationForest,
    KMeansIsolationTree,
    KMeansIsolationTreeNode,
    find_optimal_kmeans,
)


def test_public_imports() -> None:
    assert IsolationForest is not None
    assert IsolationTree is not None
    assert IsolationTreeNode is not None
    assert KMeansIsolationForest is not None
    assert KMeansIsolationTree is not None
    assert KMeansIsolationTreeNode is not None
    assert find_optimal_kmeans is not None
