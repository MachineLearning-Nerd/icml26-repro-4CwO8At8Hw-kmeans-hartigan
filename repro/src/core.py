"""Clean-room Lloyd versus Hartigan k-means finite-proxy primitives.

Two-cluster Gaussian mixture model in R^d: means mu_1*, mu_2* ~ N(0, I_d), isotropic noise
sigma^2 I_d, n samples.  In the high-noise regime sigma^2 > n:

  Lloyd's algorithm   -- a partition is a FIXED POINT if one Lloyd step (assign-to-nearest-
                         centroid then recompute centroids) returns the same partition.
                         Theorem 1.1: with high probability, essentially EVERY (balanced)
                         partition is a Lloyd fixed point -> Lloyd makes no progress.
  Hartigan's algorithm -- greedy single-point reassignment that strictly decreases the
                         k-means objective; terminates at a fixed point.  Theorem 1.1: with
                         high probability there are NO incorrect fixed points -> Hartigan
                         recovers the correct clustering.

Decay rates (Cor 3.8 / 3.12):
  P(not a Lloyd fixed point)  ~  (1 - 1/n^2)^{d/4}
  P(Hartigan incorrect fixed) ~  (1 - 1/(4 sigma^4))^{d/4}

The functions implement the model and algorithms used by the finite audit;
they do not establish the paper's theorem statements.
"""
from __future__ import annotations
import numpy as np


def sample_gmm(n, d, sigma, rng, n_clusters=2):
    """Two-cluster GMM: means ~ N(0, I_d), points = mean[label] + sigma * z.
    Returns X (n x d), true_labels (n,), means (n_clusters x d)."""
    means = rng.standard_normal(size=(n_clusters, d))
    labels = rng.integers(0, n_clusters, size=n)
    X = means[labels] + sigma * rng.standard_normal(size=(n, d))
    return X, labels, means


def centroids(X, labels, K):
    """Cluster centroids for the given labeling."""
    d = X.shape[1]
    mus = np.zeros((K, d))
    for k in range(K):
        m = labels == k
        if m.sum() > 0:
            mus[k] = X[m].mean(axis=0)
        else:
            mus[k] = rng_default().standard_normal(d) * 1e-3
    return mus


def assign_nearest(X, mus):
    """Assign each point to its nearest centroid."""
    D = ((X[:, None, :] - mus[None, :, :]) ** 2).sum(axis=2)
    return D.argmin(axis=1)


def is_lloyd_fixed_point(X, labels, K):
    """A partition is a Lloyd fixed point iff assign-nearest(centroids(labels)) == labels."""
    mus = centroids(X, labels, K)
    new_labels = assign_nearest(X, mus)
    return bool(np.array_equal(new_labels, labels))


def lloyd(X, labels0, K, max_iter=100):
    """Lloyd's algorithm from an initial labeling."""
    labels = labels0.copy()
    for _ in range(max_iter):
        mus = centroids(X, labels, K)
        new_labels = assign_nearest(X, mus)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
    return labels


def kmeans_objective(X, labels, K):
    mus = centroids(X, labels, K)
    return float(np.sum((X - mus[labels]) ** 2))


def hartigan_step(X, labels, K, rng):
    """One full Hartigan sweep: for each point (random order), move it to the cluster that
    most decreases the k-means objective (if any).  Returns new labels, whether changed."""
    labels = labels.copy()
    n = len(labels)
    changed = False
    for i in rng.permutation(n):
        cur_obj = kmeans_objective(X, labels, K)
        best = labels[i]; best_obj = cur_obj
        for k in range(K):
            if k == labels[i]:
                continue
            if np.sum(labels == labels[i]) <= 1:
                continue
            cand = labels.copy(); cand[i] = k
            obj = kmeans_objective(X, cand, K)
            if obj < best_obj - 1e-12:
                best_obj = obj; best = k
        if best != labels[i]:
            labels[i] = best; changed = True
    return labels, changed


def hartigan(X, labels0, K, rng, max_sweeps=50):
    """Hartigan's algorithm: greedy single-point reassignments decreasing the objective."""
    labels = labels0.copy()
    for _ in range(max_sweeps):
        labels, changed = hartigan_step(X, labels, K, rng)
        if not changed:
            break
    return labels


def clustering_accuracy(true_labels, pred_labels, K):
    """Best-over-permutation accuracy (handles label swapping)."""
    from itertools import permutations
    best = 0
    for perm in permutations(range(K)):
        mapped = np.array([perm[p] for p in pred_labels])
        acc = np.mean(mapped == true_labels)
        best = max(best, acc)
    return float(best)


_rng = np.random.default_rng(0)
def rng_default():
    return _rng
