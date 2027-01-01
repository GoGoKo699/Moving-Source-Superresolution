# Moving-source superresolution

**Can a telescope tell one moving point of light from two without knowing the path?** Even a bound on speed leaves a measurable price for reading photons one at a time. With $`N`$ photons in a fixed exposure, the smallest detectable separation scales as $`N^{-2/5}`$ for the best adaptive single-photon receiver. Interfering disjoint pairs reaches $`N^{-1/2}`$, the limit even for a joint measurement of the whole exposure.

Two photons emitted close together nearly share a centroid. Interference tests their spatial agreement directly. An individual receiver can use one photon to aim a measurement on the next, but the first position estimate has noise of its own.


**[What rounded timestamps erase](science/rounded-times.md)** — With Lipschitz speed L and equal time bins of width h, the separation scale for constant error becomes max{σ/√N, Lh}. Below Lh/2 even the entire optical experiment can be identical.

## If only half the photons can interfere

At separation $`4\sigma/\sqrt N`$ and fixed positive speed bound, the best equal-prior success is **61.0600%** in the limit. Compare adjacent photons in arrival order and declare two emitters at the first antisymmetric outcome. Singles can guide the selection of pairs, even across the whole exposure, without improving this limit.

The [pair budget theorem](science/pair-budget.md) gives the limiting success for every pair fraction. We derive the receiver and construct one distribution of allowed paths for both hypotheses. [Superresolution Block Size](https://github.com/GoGoKo699/Superresolution-Block-Size) proves the converse for adaptive measurements with only classical memory between groups.

## How motion changes resolution

Suppose the centroid can move by at most $`L|t-u|^\alpha`$ between times $`t`$ and $`u`$, with fixed $`L\gt0`$ and $`0\lt\alpha\le1`$. The table gives orders of physical separation at fixed error for a known Gaussian intensity width. Smaller separations mean finer resolution.

| Receiver | General order | Bounded speed, $`\alpha=1`$ |
| --- | --- | --- |
| Positions only | $`\max\{N^{-1/4},N^{-2\alpha/(4\alpha+1)}\}`$ | $`N^{-1/4}`$ |
| Adaptive individual measurements | $`N^{-2\alpha/(4\alpha+1)}`$ | $`N^{-2/5}`$ |
| Pairs or arbitrary joint measurements | $`\max\{N^{-1/2},N^{-2\alpha/(2\alpha+1)}\}`$ | $`N^{-1/2}`$ |

Halving the target separation in the bounded-speed case changes the power-law photon budget by a factor of $`4`$ with pairs, $`2^{5/2}`$ with adaptive individual measurements and $`16`$ with positions alone. These comparisons give no absolute photon count or finite-sample crossover.

The experiment supplies independent uniform arrival times over a unit exposure and one addressable photon per time. The path is fixed before the times are drawn. Under the two-source hypothesis the points are equally bright, mutually incoherent and separated by a specified distance $`d`$. The guarantees hold in the worst case over allowed paths. They assume ideal timing, optical access and, for interference, synchronization. All alignment photons count.

## How many photons must interfere?

For bounded speed, a number proportional to the total photon count must participate in coherent processing to reach the joint limit. Disjoint pairs suffice. The [processor budget theorem](science/budget.md) allows adaptive routing and counts admissions across the exposure. It places no lower bound on simultaneous memory size.

To use individual photons, divide the exposure into short bins, estimate the position from half of each usable bin and sort the remaining photons into spatial modes about that estimate. Subtract the known pilot noise and combine the bin results to decide between one point and two.

## Read the science

- [Experiment and resolution theorem](science/model.md) defines the three receiver classes and the order of the worst-case and time averages.
- [Receivers](science/receivers.md) constructs the pair test and a local alignment procedure that pays for its pilot photons.
- [Converse](science/converse.md) constructs two motion distributions that agree on every single-photon marginal. It bounds what even a receiver choosing its next photon adaptively can learn.
- [Physical consequences](science/README.md) explains why timing, motion and storage matter. [Related work](references/related-work.md) separates the result from known interference and imaging methods.

## Learn and reproduce

Start with the [learning bridge](learning/BRIDGE.md) or follow the [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) maps specific questions to proofs.

Run the [finite checks](verification/README.md) from the repository root.

```bash
python3 verification/check.py
```

The checks test optical probabilities and finite statistical identities. The bounds for arbitrary receivers rely on the proofs.

## How many exact timestamps offset a coarse camera clock?

With M precisely timed photons among N, the optimal separation for a moving Gaussian source has order max(σ/√N, min(Lh,σ/√M)) when the other arrivals reveal bins of width h.

[Derivation](science/partial-timing.md) · [Worked connection](learning/BRIDGE.md) · [Finite check](verification/check_partial_timing.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
