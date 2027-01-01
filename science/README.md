# What timing buys the observer

Imagine a telescope with an accurate clock and an uncertain pointing direction. A blur seen in one photograph could be source separation, pointing motion or both. With the individual photons still available, a useful question is how often two of them share almost the same pointing error.

## Reading route

1. The [model and theorem](model.md) define resolution through two decision errors and fix which timing information is available.
2. The [receivers](receivers.md) convert short time gaps into either an interference test or a local alignment measurement. The same section derives a position-only benchmark.
3. The [converse](converse.md) hides the separation from each one-photon marginal. It bounds a receiver that can adapt both its measurement and the order in which it reads photons.
4. The [processor budget](budget.md) allows a mixture of the two strategies, including adaptive routing. It quantifies how many photons must be available for quantum processing across arrivals.
5. [Success with a limited number of pairs](pair-budget.md) changes the score to equal priors at the worst common path. It counts pairs on each history and derives the limiting constant without quantum memory between measurements.

## A worked example at bounded speed

Take the optical width and the maximum motion over the unit exposure as one. At target separation $`d=N^{-1/2}`$, a short bin has width of order $`N^{-1/2}`$. It contains order $`\sqrt N`$ photons on average. There are order $`N`$ disjoint pairs in total. An interference coincidence has probability of order $`1/N`$ under the alternative. Their product is order one, the scale needed for a fixed error after adjusting constants.

For a receiver with classical feedback, the relevant count includes every ordered pair in the same bin, of order $`N^{3/2}`$. Even this larger count times $`d^4`$ tends to zero. At $`d=N^{-2/5}`$, the count grows to order $`N^{8/5}`$ and compensates for the fourth power. A pilot mean followed by mode sorting attains that scale because the shared alignment error can be accounted for exactly.

The difference has a practical consequence in the ideal model. A processor admitting $`B`$ photons first changes the power law when its budget grows faster than $`N^{4/5}`$. For example, at $`B=\lfloor N^{9/10}\rfloor`$ the separation scale is $`N^{-9/20}`$. A linear number of admissions reaches $`N^{-1/2}`$. Only one pair needs to interfere at a time.

## Why an evenly spaced clock can lose information

Replace the random times by $`t_i=i/N`$, keeping every other assumption. For any class in the [main table](model.md#resolution-theorem) with random-time scale $`D`$, the regular-grid scale is

```math
D_{\mathrm{grid}}=\max\{D,LN^{-\alpha}\}.
```

**Lower bound.** If $`d\le LN^{-\alpha}`$, choose a random single-source path taking independent fair values $`\pm d/2`$ at grid points. Interpolate linearly and keep the first value constant to the left. An increment over time $`v`$ is bounded by $`d\min(1,Nv)\le Lv^\alpha`$. Its averaged input equals the input of a stationary pair centered at zero, including every correlation. No test can beat chance. This construction is possible because the schedule is fixed in advance.

For the other terms the [knot construction](converse.md#matching-the-two-one-photon-laws) still applies. Assign a grid time exactly on a knot to either incident interval within the mesh. Each index has at most $`2\lfloor 2Nh\rfloor`$ neighbors within $`2h`$. Thus the edge count is at most $`2N^2h`$. The joint and individual lower bounds follow as before, and the stationary direct-imaging bound is independent of timing.

**Upper bound.** Take $`d`$ at least a large enough constant times $`LN^{-\alpha}`$. The bin count $`J`$ in the [receiver proof](receivers.md) then satisfies $`J\le N/2`$ for large $`N`$. There are at least $`N/4`$ disjoint pairs. By Cauchy–Schwarz, the ordered pair count is at least $`N^2/J-N\ge N^2/(2J)`$. The conditional error bounds apply with these deterministic counts. Taking a large enough multiple of $`D`$ as well proves the claim.

In particular, random times improve the joint exponent for $`\alpha\lt1/2`$ and the individual and position-only exponents for $`\alpha\lt1/4`$. The useful feature is a supply of very short gaps. This comparison concerns **which times are sampled**. A deliberately designed schedule containing simultaneous doublets would be a different experiment.

## Experimental boundary

The count $`N`$ refers to available spatial registers with preserved timing labels. A detection timestamp produced by absorbing a photon does not also supply that photon for interference. A telescope would need suitable temporal modes, delay or storage, and high overlap in degrees of freedom other than the spatial signal. A constant background of spurious coincidences can overwhelm a signal proportional to squared separation. The theorem makes no guarantee for such a floor.

The individual construction assumes a recenterable sorter resolving the full Hermite–Gaussian order and a calibrated point-spread width. Its converse allows any one-use individual measurement, including a more sophisticated sorter. Neither result prices detector fabrication or classical processing. The exponent $`\alpha=1/2`$ denotes a deterministic Hölder class with a fixed constant. An ordinary Brownian trajectory almost surely lacks that bound.

[Related work](../references/related-work.md) · [Finite checks](../verification/README.md) · [Learning bridge](../learning/BRIDGE.md)


**[What rounded timestamps erase](../science/rounded-times.md)** — With Lipschitz speed L and equal time bins of width h, the separation scale for constant error becomes max{σ/√N, Lh}. Below Lh/2 even the entire optical experiment can be identical.

## [How many exact timestamps offset a coarse camera clock?](partial-timing.md)

With M precisely timed photons among N, the optimal separation for a moving Gaussian source has order max(σ/√N, min(Lh,σ/√M)) when the other arrivals reveal bins of width h.
