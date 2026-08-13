# Methods

## Model

For each seeded trial, two random centers are sampled from `N(0, I_d)`. Labels are sampled from two classes and observations are generated as the selected center plus isotropic Gaussian noise. The audit uses `n=20`, `sigma=sqrt(n+5)` for the high-noise checks, and selected dimensions listed in the claim pages.

## Algorithms

- Lloyd computes cluster centroids and reassigns every sample to its nearest centroid until the labels stop changing.
- Hartigan considers one sample at a time, accepts only objective-decreasing moves, and skips moves that would empty a cluster.
- Accuracy is best-over-permutation accuracy so label names do not affect the score.

The implementation is dependency-light NumPy code. It is intentionally a finite diagnostic and does not implement the paper's proof machinery, all-partition events, NMI, k-means++, PCA, SDP, spectral clustering, or real-data pipelines.
