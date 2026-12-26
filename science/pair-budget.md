# How much is one pair worth?

A coincidence can reveal two emitters without locating the image. If only half the photons can interfere, can measurements on the other half guide the telescope to more informative pairs?

**The best limiting success is 61.0600%.** Adjacent pairs attain it. Allowing the remaining photons to guide every choice leaves this limit unchanged.

## Count the pairs on every history

Take the [Gaussian experiment](model.md#the-optical-experiment) with intensity standard deviation $`\sigma`$, full separation $`d=4\sigma/\sqrt N`$ and fixed positive speed bound $`L`$. The centroid path $`c`$ is fixed before the $`N`$ independent uniform times on $`[0,1]`$ are drawn. The whole time list is available. Each emitter label under the alternative is a fresh fair sign.

A step selects one or two untouched photons, measures them jointly by any POVM and retires them. The apparatus can use fresh ancillas. Only classical information passes to the next step. The order, membership, measurement and stopping rule can all depend on earlier outcomes and randomization. There is no independent tracking record.

Let $`P`$ be the largest allowed number of pairs on **any** history. For a decision $`T`$, define equal-prior success at the worst **common** path by

```math
S_N(P)=\sup_T\inf_c
\frac{\Pr_{0,c}(T=0)+\Pr_{1,c}(T=1)}{2}.
```

The probabilities include the random schedule. Here 1 means two emitters. This loss differs from the [maximum of two worst errors](model.md#receivers-and-risk). The [processor budget](budget.md) also allows a persistent quantum memory, which is outside this result.

**Pair budget theorem.** Uniformly for integers $`0\le P\le\lfloor N/2\rfloor`$,

```math
S_N(P)=1-\tfrac12 e^{-P/N}+o(1).
```

| Photons allowed in pairs | Pair cap | Limiting success |
| --- | --- | --- |
| None | 0 | 0.500000 |
| At most half | $`\lfloor N/4\rfloor`$ | 0.610600 |
| All | $`\lfloor N/2\rfloor`$ | 0.696735 |

Two photons spend one pair. Allowing $`\lfloor N/2\rfloor`$ photons into pairs buys $`\lfloor N/4\rfloor`$ comparisons.

## Adjacent pairs attain the limit

Sort the times and compare ranks 1 and 2, then 3 and 4, continuing through rank $`2P`$. Declare two sources at the first antisymmetric outcome. Otherwise declare one. The unused singles need no measurement.

For two pure packets whose centers differ by $`z`$, the [antisymmetric probability](receivers.md#pair-interference) is

```math
f(z)=\frac{1-e^{-z^2/(4\sigma^2)}}{2}.
```

At centroid difference $`v`$ the null probability is $`f(v)`$. Averaging the four possible source labels gives

```math
p_1(v)=\tfrac12 f(v)+\tfrac14 f(v+d)+\tfrac14 f(v-d).
```

At zero drift the null cannot click. Opposite signs occur half the time, so

```math
p_1(0)=\frac{1-e^{-4/N}}4=\frac1N+O(N^{-2}).
```

Both response functions are even and their second derivatives are bounded by a constant times $`1/\sigma^2`$. The change for either hypothesis is therefore $`O(v^2/\sigma^2)`$. An adjacent spacing $`G`$ has tail probability $`(1-g)^N`$ for $`0\le g\le1`$ by the uniform order-statistic density. Thus

```math
\mathbb E G^2=\frac{2}{(N+1)(N+2)},\qquad |v|\le LG.
```

Conditional on the schedule and path, disjoint comparisons are independent. Couple each to its zero-drift version, then sum the mismatch probabilities and average over the schedule. The total cost is $`O(L^2/(\sigma^2 N))`$, uniformly in the path. Independence of the spacings is unnecessary. The false-alarm probability vanishes and the miss probability is

```math
(1-p_1(0))^P+o(1)=e^{-P/N}+o(1).
```

The same calculation works for pairs of predetermined ranks with fixed difference $`k`$. The spacing has second moment $`k(k+1)/[(N+1)(N+2)]`$ by the beta law. For example, pair ranks 1 and 3 in each successive quartet to attain the half-photon benchmark with nonadjacent comparisons.

## One prior for both scenes

To limit every strategy, it suffices to bound its average success over one distribution of allowed paths, chosen independently of the times and used under both hypotheses. The [matched priors](converse.md#matching-the-two-one-photon-laws) for the original resolution theorem use different path laws. That argument alone would leave a gap for this score.

Use amplitude units $`x=c/(2\sigma)`$. Fix $`A\ge1`$, take $`N`$ large and divide the exposure into

```math
J=\left\lfloor\frac{L\sqrt N}{4\sigma A}\right\rfloor
```

equal intervals. At the $`J+1`$ knots draw independent fair signs $`X_j`$. Interpolate the values $`AX_j/\sqrt N`$ linearly. The largest physical slope is $`4\sigma AJ/\sqrt N\le L`$. Every draw is a legal deterministic path. Only the proof uses the signs.

A time $`t`$ has an interpolation row $`h(t)`$ with two neighboring weights $`1-r,r`$, where $`r`$ is its fractional position in its interval. The row norm squared is at least $`1/2`$. A measurement touches at most four knots. If $`M_j`$ counts arrivals in interval $`j`$, no knot can be touched by more than $`R=2\max_j M_j`$ steps, whatever the outcomes. Since

```math
\mathbb E\sum_j(M_j-N/J)^2=N(1-1/J),
```

bounding the largest centered count by the Euclidean norm gives $`\mathbb E R\le 2(N/J+\sqrt N)=o(N)`$ for each fixed $`A`$.

## Why the singles cannot recover a second signal

The [adaptive converse in Superresolution Block Size](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/eab9df568f261d91627ef57242f35b3cb159fdea/science/lipschitz.md) proves the next two steps. Its proof takes the full classical history into account.

1. After averaging the path, refreshing the relevant knots independently **between** measurements changes the whole record by vanishing total variation. Within each pair both photons still see the same path. The bound depends on the visit count above.
2. In each fresh group with interpolation rows $`H`$, the informative spatial orders can be simulated by Poisson counts. Their means are $`(\lambda_j+u)/N`$, where $`u=0,1`$ and the $`\lambda_j`$ are the eigenvalues of $`A^2HH^{\mathsf T}`$. At least one eigenvalue is at least $`A^2/2`$. Removing the signal from that count costs at most $`1/A`$ in total variation over the whole exposure.

A single then provides only background. A pair has at most one count left, and its background can be generated without knowing the hypothesis. Give the simulator $`P`$ independent signal counts of mean $`u/N`$ in advance. It spends one whenever a pair is requested. Under one source they all vanish. Under two sources they all vanish with probability $`e^{-P/N}`$. No decision based on the simulated record can improve on observing those counts directly.

Take the photon limit at fixed $`A`$, then let $`A`$ grow. This proves the upper bound and explains why feedback cannot recover the lost factor of two in the exponent. The [timing refinement](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/eab9df568f261d91627ef57242f35b3cb159fdea/science/lipschitz.md#when-long-gaps-cost-information) shows why a requirement to use long gaps for a positive fraction of pairs loses information.

## Why positive speed matters

For an unknown **constant** center, image half the photons and project the rest onto the Gaussian centered at the sample mean. Reject if any projection misses. In amplitude units the pilot error multiplied by $`\sqrt N`$ tends to $`Z\sim\mathcal N(0,1/2)`$ under either hypothesis. The independent emitter shifts contribute vanishing variance to this scaled mean. Given a scaled error $`z`$, each remaining photon passes with probability

```math
e^{-(z^2+u)/N}\cosh(2z\sqrt u/N).
```

Over half the exposure the all-pass probability tends to $`\mathbb E e^{-(Z^2+u)/2}=\sqrt{2/3}\,e^{-u/2}`$, by uniform convergence on bounded sets and tightness. Singles alone therefore achieve $`1/2+\sqrt{2/3}(1-e^{-1/2})/2\simeq0.660633`$. The positive speed allowance, however small and fixed, is essential to the common-path construction.

[Scientific guide](README.md) · [Finite checks](../verification/README.md)
