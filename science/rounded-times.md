# What rounded timestamps erase

With Lipschitz speed L and equal time bins of width h, the separation scale for constant error becomes max{σ/√N, Lh}. Below Lh/2 even the entire optical experiment can be identical.

Use the [uniform arrival model](model.md) with exponent one. Let 1/h be integral. Supply the bin of each independently indexed photon, without arrival ranks or any other sub-bin record. In particular the registers are not arranged by exact time. Fix L and σ > 0. For any fixed target worst-case error strictly between zero and one half the threshold has the stated order as N grows and h vanishes. We use 0 < d ≤ σ.

## Identical experiments

Under the single source traverse [−d,d] linearly in the first bin and reverse direction in each successive bin. For the pair do the same with centroid interval [−d/2,d/2]. Both paths are continuous and their speeds are at most L if 2d ≤ Lh. Within any bin a uniform time gives a uniform point on the first interval. In the second experiment a fair shift of ±d/2 gives exactly the same law. Conditional on the indexed bins the times remain independent uniforms within them. Thus all conditional spatial product densities and the bin law coincide, before any measurement. This argument would not justify equality given sub-bin ordering.

For the other obstruction use a stationary centroid at zero under both hypotheses. The squared fidelity of a single null photon with the alternative mixture is exp(−d²/(16σ²)). Its Nth power bounds trace distance from above by the square root of one minus that power. Small enough d√N/σ cannot achieve the requested error.

## Matching using only bins

Suppose L > 0 and d ≥ 32 Lh. Group consecutive bins in blocks of floor(d/(16Lh)) bins, allowing a shorter last block. Within each block form disjoint pairs by register index. The number of blocks is at most 1 + 32 L/d, so d ≥ Cσ/√N gives at least N/3 pairs for large N. When L = 0 just make one block.

Conditional on times, a pair of points at distance z produces an antisymmetric result with probability (1−exp(−z²/(4σ²)))/2 by the [two-photon receiver](receivers.md). Under the null z ≤ d/16. Under the alternative the signs differ half the time and then z ≥ 15d/16. The respective probability bounds are at most d²/(2048σ²) and at least d²/(40σ²), using 1−exp(−u) ≥ u/2 up to one at the lower endpoint. Threshold the empirical fraction at d²/(100σ²). The independent, possibly unequal Bernoulli rates are bounded on the relevant side by these constants, so binomial comparison and Chernoff give error at most exp(−cNd²/σ²) uniformly. No trajectory fit or appeal to the order within a bin is required.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_rounded_times.py)

Run `python3 -B verification/check_rounded_times.py` from the root.
