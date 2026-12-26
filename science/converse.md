# How much can earlier photons reveal?

To defeat a receiver that learns the trajectory, construct two random paths that give exactly the same state for any one photon. All evidence must then come from correlations. We first limit the number of photons that carry those correlations. For an individual measurement we must also limit how much earlier observations reveal about the current photon.

Use the [experiment](model.md) and put $`\delta=d/\sigma`$. For priors supported on the allowed paths, let $`P_0,P_1`$ be the resulting laws of the observed data, including the times. The larger worst-case error is at least

```math
\frac{1-\mathrm{TV}(P_0,P_1)}{2}.
```

Each worst-case error dominates its prior average, and the sum of the two averages is at least one minus total variation. For quantum states we can upper bound the total variation of any readout by trace distance, half the trace norm of their difference. We use natural logarithms for information.

## Matching the two one-photon laws

Suppose $`L\gt0`$. Set $`h=(2d/L)^{1/\alpha}`$. At multiples of $`h`$ covering the exposure, draw independent uniform angles measured in turns. Interpolate on each interval along the shorter arc at constant speed. Either rule for an exact tie works. If $`\theta(t)`$ is the angle, let

```math
U(t)=4\,\mathrm{dist}(\theta(t),\mathbb Z)-1.
```

Rotational symmetry gives a uniform angle at every fixed time, so $`U(t)`$ is uniform on $`[-1,1]`$. Its speed is at most $`2/h`$ almost everywhere. Take the two centroid priors

```math
c_0(t)=dU(t),\qquad c_1(t)=dU(t)/2.
```

Each path has increments bounded by $`2d\min(1,|t-u|/h)\le L|t-u|^\alpha`$. The priors depend on the candidate distance. They are drawn independently of the arrival times, as required by the minimax risk.

Under the null, the emitting position is uniform on $`[-d,d]`$. Under the alternative, adding a fair independent displacement $`\pm d/2`$ to the uniform center on $`[-d/2,d/2]`$ gives exactly the same law. This identifies the whole averaged one-photon density operator, including its off-diagonal entries.

Condition on all times. For photon $`i`$ let $`S_i`$ denote the two independent knot variables at its interval endpoints. Join two indices by an edge whenever the sets of variables they use overlap. The graph is fixed by the times. Write $`E`$ for its number of edges and $`M`$ for the number of nonisolated vertices. Shared endpoints require a time difference at most $`2h`$. Hence

```math
M\le\min(N,2E),\qquad
\mathbb E E\le 2N^2\min(1,h).
```

The bound uses the uniform time law, even near the edges of the exposure. A time exactly at a knot has probability zero.

## Every joint measurement

Isolated vertices factor out of both states as identical independent factors. For the remaining $`M`$ photons, condition on the knots and signs. The actual positions $`z_i`$ lie in $`[-d,d]`$. Squared overlap with the product of centered photons is

```math
\prod_i|\langle\psi_0|\psi_{z_i}\rangle|^2
=\exp\left(-\sum_i z_i^2/(4\sigma^2)\right)
\ge e^{-M\delta^2/4}.
```

The pure-state trace distance to that product is at most $`\delta\sqrt M/2`$. Use convexity for each mixture, the triangle inequality between the two, and Jensen's inequality over times. For any readout this gives

```math
\mathrm{TV}(P_0,P_1)
\le \delta\sqrt{\min(N,4N^2h)}.
```

Thus even a collective receiver with perfect timing faces a shortage of informative photons when most arrivals have no close neighbor.

## The information in one measurement

Fix any individual POVM. Write $`p_z(y)=\langle\psi_z|F_y|\psi_z\rangle`$ for one outcome probability and $`q(y)`$ for its uniform average over $`[-d,d]`$. Start with a finite partition of the outcomes. With $`\psi'_z`$ the derivative in the translation parameter,

```math
|p'_z(y)|\le
2\sqrt{p_z(y)\langle\psi'_z|F_y|\psi'_z\rangle}.
```

Bound the oscillation (maximum minus minimum over the interval) by the integral of the absolute derivative. Cauchy–Schwarz and $`\int p_z(y)\,dz=2d q(y)`$ give

```math
\begin{aligned}
\sum_{y:q(y)\gt0}\frac{(\mathrm{osc}\,p_z(y))^2}{q(y)}
&\le 8d\int_{-d}^d\|\psi'_z\|^2\,dz\\
&=4\delta^2.
\end{aligned}
```

Here we summed the effects to the identity and used $`\psi'_z(y)=(y-z)\psi_z(y)/(2\sigma^2)`$ in the position representation. An outcome with zero average has zero probability throughout the interval by continuity. The estimate remains valid near a dark output, where a pointwise likelihood ratio bound would be problematic.

For each hypothesis, average over the fresh source sign for a fixed pair of knots. If the knots have posterior $`\pi`$ instead of their original law $`\pi_*`$, each output probability changes from $`q(y)`$ by at most the oscillation above times $`\mathrm{TV}(\pi,\pi_*)`$. Thus the predictive law $`p_\pi`$ obeys

```math
D(p_\pi\Vert q)\le
4\delta^2\,\mathrm{TV}(\pi,\pi_*)^2.
```

We used $`D(p\Vert q)\le\sum_y(p(y)-q(y))^2/q(y)`$. Taking the supremum of relative entropy over finite measurable partitions gives the same bound for general outcomes. This argument applies to a fixed measurement at any given history, so it does not restrict subsequent choices to use coarse outcomes.

A second consequence pays for learning the knots. **Any** mixture of positions in $`[-d,d]`$ has divergence to $`q`$ at most $`4\delta^2`$, by the same oscillation bound. For any hidden variable generating such a mixture the mutual information with this outcome is therefore at most $`4\delta^2`$. Indeed, the average conditional divergence to a common reference equals the mutual information plus the marginal divergence to that reference.

## Adaptive order and classical feedback

Fix the schedule and one hypothesis. Run the receiver on the true mixture, with transcript law $`P`$. Compare it to the same policy on independent photons whose positions are redrawn uniformly in $`[-d,d]`$, with transcript law $`Q`$. The latter law is common to the two hypotheses. Include every classical choice and random seed in the record. We can draw all independent random bits at the start.

For each fixed label $`i`$, let $`H_i`$ be the transcript stopped just before its measurement, including the decision to choose it. Pad a terminated strategy with trivial measurements. Given $`H_i`$ the sign for this photon is still fresh. The reference uses the law $`q`$ of the measurement selected at that history. Chain relative entropy in chronological measurement order, then group the summands by the label actually used. Each label occurs exactly once. The predictive bound and Pinsker's inequality give

```math
\begin{aligned}
D(P\Vert Q)
&\le 4\delta^2\sum_i\mathbb E_P
  \mathrm{TV}\big(P_{S_i\mid H_i},P_{S_i}\big)^2\\
&\le 2\delta^2\sum_i I(S_i;H_i).
\end{aligned}
```

To bound one term, reveal the collection $`R_i`$ of all other knots to the analysis. These variables are initially independent of $`S_i`$, so

```math
I(S_i;H_i)\le I(S_i;H_i\mid R_i).
```

Apply the chain rule to this stopped transcript, padding after the stopping decision with deterministic symbols. The choice to stop or to measure a particular label is determined by the previous record and independent random bits. Conditional on that record and $`R_i`$, a nonneighbor's position depends only on already specified knots and a fresh independent sign. It contributes zero. Each earlier neighbor contributes at most $`4\delta^2`$ by the common-reference information bound, even with the extra conditioning. Crucially, the outcome of photon $`i`$ itself is absent.

It follows that $`I(S_i;H_i)\le4\delta^2\deg(i)`$. Summing the degrees gives $`D(P\Vert Q)\le16E\delta^4`$. This argument works without a fixed measurement order. Conditioning only on which photon the policy happened to select, while discarding its selection history, could change the knot prior.

Average conditional divergence over the common schedule law. Apply Pinsker to each hypothesis relative to the same independent experiment and use the triangle inequality. We obtain

```math
\mathrm{TV}(P_0,P_1)
\le 8\delta^2 N\sqrt{\min(1,h)}.
```

The two factors of squared separation in divergence have different origins. Earlier photons reveal limited information about the local path. The current photon converts only a fraction of that information into evidence for the decision.

## Direct imaging and the stationary limit

Give the position receiver the stationary path $`c=0`$. Against a centered Gaussian position $`X`$ the alternative likelihood ratio is

```math
\ell(X)=e^{-d^2/(8\sigma^2)}\cosh(dX/(2\sigma^2)).
```

The Gaussian exponential moment gives $`\mathbb E_0\ell^2=\cosh(\delta^2/4)`$. For $`N`$ independent positions the chi-squared divergence is $`\cosh(\delta^2/4)^N-1`$. Since $`\log\cosh u\le u^2/2`$, this is small for small $`N\delta^4`$. Total variation is at most half the square root of that divergence. Direct imaging also inherits the adaptive individual bound.

For arbitrary quantum measurements the same stationary experiment has squared fidelity $`e^{-N\delta^2/16}`$ with the pure null, giving trace distance at most $`\sqrt{1-e^{-N\delta^2/16}}`$. This recovers the universal stationary lower bound even at $`L=0`$.

## Closing the fixed-error bounds

For fixed positive $`L`$, inserting $`h=(2d/L)^{1/\alpha}`$ in the two graph bounds gives the lengths $`r_2,r_4`$ in the [theorem](model.md). Taking a sufficiently small multiple of the larger applicable lower-bound scale makes total variation less than $`1-2\epsilon`$. For the upper bounds the [bin width](receivers.md) is within fixed factors of $`\min(1,h)`$. The sufficient quantities grow with the corresponding powers of separation, and for the individual receiver $`r_4/(\sigma N^{-1/2})`$ diverges at fixed positive $`L`$. Thus a sufficiently large multiple of each scale achieves the target. No comparison requires the path to be fitted from an independent data set.

[Limited processor access](budget.md) · [Physical interpretation](README.md)
