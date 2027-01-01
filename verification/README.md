# Reproducing the numerical checks

From the repository root, run the following command with Python 3.9 or newer.

```sh
python3 -B verification/check.py
```

The fifteen checks use the Python standard library, deterministic quadrature and
finite enumeration. They require no downloads or random seeds. A successful
run ends with `OK`. To isolate the check of the common alignment estimate, run

```sh
python3 -B verification/check.py ImagingChecks.test_shared_pilot_and_count_variance
```

The calculations check specific identities in the [model](../science/model.md),
[receivers](../science/receivers.md), [converse](../science/converse.md) and
[pair budget](../science/pair-budget.md).
The general minimax statements depend on the proofs in those files.

## What the checks compare

| Check | Independent calculation |
| --- | --- |
| Gaussian modes | Integrate the spatial intensity to recover its variance. Generate normalized Hermite–Gaussian modes recursively and integrate each amplitude overlap through order 12. Compare the squared projections with Poisson probabilities. |
| Antisymmetric projection | Integrate the squared antisymmetrized two-photon wavefunction on a two-dimensional grid. Average over the source labels and check the coincidence threshold at both extremes of the permitted within-bin drift. |
| Direct imaging | Enumerate two source signs and integrate over both Gaussian readouts. Compare the first two moments of the squared position difference with the receiver formulas. |
| Shared pilot | For bins of 2, 3, 5 and 8 photons, enumerate every sign assignment, integrate over the pilot mean and sum over total measured mode order. Compare the mean and variance of the corrected statistic with the closed forms. |
| Bin occupancy | Enumerate all assignments to bins for three small schedules. Check the mean number of disjoint pairs and both moments of the ordered-pair count used to weight bins. |
| Rate predictions | Insert four sets of predicted exponents into exact expected counts at two photon budgets. Check the resulting dimensionless quantities in the sparse, transition and dense regimes. |
| Folded paths | Exercise a shortest arc that crosses phase zero. Check the Hölder bound on sampled points and integrate the probability of a nearby photon, including the two ends of the observation interval. |
| Singleton cancellation | At two fixed angular increments, average over the starting phase. Compare diagonal and off-diagonal density kernels under each prior with the kernel averaged over a uniform displacement. |
| Local measurement | Rotate the first two spatial modes and group higher orders into one outcome. Evaluate extrema at endpoints, zeros and stationary points, then check the weighted squared oscillation bound using the displacement-averaged probabilities. |
| Two-photon information | In the zero-delay limit compare an adaptive three-outcome measurement with the spatial swap test. Halving the separation reduces the null-to-alternative relative entropy by factors close to 16 and 4, respectively, for these two examples. |
| Adaptive admission | Evaluate the classical affinity of a two-step [processor](../science/budget.md) with an outcome-dependent admission. Check both the weighted inequality and the hard cap, allowing roundoff of 1e-14. |
| Regular grid | Enumerate signed [grid paths](../science/README.md#why-an-evenly-spaced-clock-can-lose-information) for three sizes and three smoothness values. Compare a product kernel with the full path average and check the motion bound to 1e-14. |
| Pair budget | Check one disjoint pair per complete quartet for both rank gaps. Average the SWAP response over all four source labels and bound its change under drift. Use the probability of odd relative order to recover 0.6105996085 to within 1e-7 at ten million photons and the next three counts. |
| Random gaps | Integrate the binomial survival function of the first two order statistics to check the second moments of the Beta spacings for adjacent photons and photons with one intervening arrival. |
| Signed knots | Enumerate the linear paths to check their slope and variance. Weight cell occupancies by their multinomial counts to check the expected maximum number of photons touching one knot. |

## Two details that affect the result

**The pilot error is shared.** For one bin let the pilot size be
$`k=\lfloor m/2\rfloor`$ and its measured mean be $`a`$. Conditional on the
actual emitter positions $`z_i`$ and this one value of $`a`$, the total
order on the remaining photons has Poisson mean

```math
\sum_{i=k+1}^m \frac{(z_i-a)^2}{4\sigma^2}.
```

The calculation sums orders 0 through 59 and checks the retained probability.
Three-node normal quadrature integrates polynomials through degree five
exactly. After averaging the counts analytically, the first two moments of
the corrected statistic are polynomials of degree at most four in the
Gaussian pilot error. The separate count summation checks that the omitted
tail is negligible for the tested bins.

**The two pair counts scale differently.** For independent uniform times
in $`J`$ equal bins, the mean of the disjoint count $`P`$ follows from
the probability that a bin has odd occupancy. For the ordered count $`W`$,
each ordered pair shares a bin with probability $`1/J`$. Hence

```math
\mathbb E P=\frac N2-\frac J4\left[1-(1-2/J)^N\right],
\qquad \mathbb E W=\frac{N(N-1)}{J}.
```

With $`\sigma=1`$, $`L=\kappa=1/8`$ and $`J=\lceil d^{-1/\alpha}\rceil`$,
the rate check evaluates $`d^2\mathbb E P`$, $`d^4\mathbb E W`$ and
$`d^4\mathbb E P`$ at the respective candidate scales. It uses the formulas
above at $`N=2^{32},2^{40}`$ without simulating that many photons. These
are checks of expected counts. Controlling the error also requires the
concentration and conditional variance arguments.

## Precision and scope

The default absolute and relative tolerances are both $`2\times10^{-11}`$.
The boundary and kernel integrals use $`2\times10^{-8}`$, and the
oscillation inequality allows $`10^{-8}`$ for quadrature error.
The finite-budget count checks use an absolute tolerance of 0.002.
The relative-entropy ratios use relative tolerances of 2% for the adaptive
example and 0.2% for the swap test because they compare finite separations
with leading powers. Coincident timestamps have probability zero under the
continuous sampling law. The zero-delay check isolates the measurement
mechanism and supplies no estimate of the frequency of usable pairs.


Run [the what rounded timestamps erase check](../verification/check_rounded_times.py) with `python3 -B verification/check_rounded_times.py` from the root. The example tests the formulas in [the derivation](../science/rounded-times.md).

## How many exact timestamps offset a coarse camera clock?

From the project root run `python3 verification/check_partial_timing.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/partial-timing.md) explains the finite example and its limits.
