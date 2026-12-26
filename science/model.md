# A moving point or a moving pair?

A moving single point can leave a wide image. The experiment asks whether its width could instead come from two points moving together. The allowed paths are deterministic. The arrival times, the source labels of individual photons and the measurement outcomes are random.

## The optical experiment

The exposure lasts one unit of time. Draw $`N\ge2`$ independent uniform times $`t_i`$ on $`[0,1]`$ and supply the entire list to the receiver. This is also the unordered time law of a homogeneous Poisson process conditioned on its count in a fixed window. Every time labels a separate one-photon spatial register. Reading a label preserves the spatial state.

The unknown centroid $`c`$ is any real path satisfying

```math
|c(t)-c(u)|\le L|t-u|^\alpha,
\qquad 0\lt\alpha\le1.
```

The receiver knows $`L,\alpha`$. No bound on the absolute location is needed. The path is chosen before the random schedule, independently of the source labels. Under the null a photon comes from the centroid. Under the alternative it comes from one of two points a distance $`d`$ apart, with independent fair signs. The candidate separation $`0\lt d\le\sigma`$ is known to the test.

For a point at $`z`$ the real wavefunction in $`L^2(\mathbb R)`$ is

```math
\psi_z(y)=(2\pi\sigma^2)^{-1/4}
              \exp[-(y-z)^2/(4\sigma^2)].
```

The known $`\sigma`$ is the standard deviation of the **intensity**. Write $`P_z=|\psi_z\rangle\langle\psi_z|`$. Conditional on the times and the path, the input is a tensor product with factors

```math
\rho_i(s)=\tfrac12(P_{c(t_i)-s}+P_{c(t_i)+s}),
\qquad s=0\ \text{or}\ d/2.
```

There is no mutual coherence between emitters, independent jitter, background count or external tracking record. This model assumes ideal collection of the specified registers. A physical device would have to supply that interface.

## Receivers and risk

- **Direct imaging** measures each position. Classical analysis can use every outcome and time.
- **Individual measurements** apply an arbitrary positive operator-valued measure (POVM) once to each selected photon. The receiver can choose its next index and measurement using the complete schedule, classical randomness and previous classical outcomes. A fresh apparatus can be used for each photon. Only classical information passes between these measurements.
- **Joint measurements** allow an arbitrary POVM on the entire spatial state. A receiver interfering only disjoint pairs belongs to this class.

Use measurable strategies, with standard Borel outcome spaces so that conditional probabilities exist. Unused photons may always be given a trivial one-outcome measurement. Classical computation is unrestricted. All pilot photons come from the same $`N`$. There is no oracle for the centroid.

For a class $`\mathcal C`$ let $`T=1`$ denote the decision for two points. Define

```math
R_{\mathcal C}(N,d)=
\inf_{T\in\mathcal C}\max\left\{
 \sup_c\Pr_{0,c}(T=1),\
 \sup_c\Pr_{d,c}(T=0)\right\}.
```

The first subscript on the probabilities is the full separation. Each probability averages over times as well as the quantum experiment. The two suprema range over the same path class. A receiver must work for every path, so different priors under the two hypotheses can certify a lower bound.

## Resolution theorem

Fix an error goal $`0\lt\epsilon\lt1/2`$, a known width $`\sigma\gt0`$, $`L\gt0`$ and $`\alpha`$ as above. Define two lengths

```math
r_p=\left(\frac{\sigma^p L^{1/\alpha}}{N^2}\right)^{1/(p+1/\alpha)},
\qquad p=2,4.
```

For each row, write $`D`$ for its displayed scale. For all sufficiently large $`N`$, the risk exceeds $`\epsilon`$ for $`d\le aD`$ and is at most $`\epsilon`$ for $`d\ge AD`$ in the stated range. The positive constants $`a,A`$ can depend on $`\alpha,\epsilon`$. How large $`N`$ must be can also depend on $`L/\sigma`$.

| Allowed observation | Separation scale |
| --- | --- |
| Joint, attained by disjoint pairs | $`D_Q=\max\{\sigma N^{-1/2},r_2\}`$ |
| Individual with classical feedback | $`D_A=r_4`$ |
| Direct imaging | $`D_I=\max\{\sigma N^{-1/4},r_4\}`$ |

The [construction](receivers.md) and [impossibility proof](converse.md) establish the two sides. This is a fixed-error testing theorem. It supplies neither a leading constant nor an estimator for a continuously unknown separation.

**An intermediate resource.** If at most $`B`$ photons can enter a joint quantum processor, with individual measurements on the rest, the scale is

```math
D_B=\max\{D_Q,\min\{D_A,\sigma/\sqrt B\}\}.
```

Use infinity for the last entry at $`B=0`$. The [processor theorem](budget.md) specifies the interface and proves this uniformly in the integer budget from zero to $`N`$.

## Reading the powers

For small $`d`$, a time interval of order $`(d/L)^{1/\alpha}`$ keeps motion below a small multiple of the target separation. There are order $`N^2(d/L)^{1/\alpha}`$ close pairs in expectation. Joint interference spends two photons per comparison and gives an event of order $`(d/\sigma)^2`$. Individual measurements accumulate a fourth-power signal in the information bound, but can exploit crowded bins beyond their number of disjoint pairs. Direct positions also face a fourth-power limit per photon at a known centroid.

For fixed positive $`L,\sigma`$, joint measurements reach the stationary exponent for $`\alpha\ge1/2`$. Direct imaging reaches its own stationary exponent for $`\alpha\ge1/4`$. Individual measurements improve on direct imaging in exponent precisely above $`1/4`$, and fall short of joint detection for every fixed $`\alpha`$ in the theorem. The bounds at both transition points use the same finite inequalities, without logarithmic factors.

A stationary unknown centroid ($`L=0`$) is a separate limit. One bin suffices in [all three constructions](receivers.md). The known-center bounds in the [converse](converse.md) give the matching $`\sigma N^{-1/2}`$ for joint and individual measurements and $`\sigma N^{-1/4}`$ for direct imaging. Substituting zero into $`r_4`$ alone would give an incorrect individual scale.

[Physical interpretation](README.md) · [Receivers](receivers.md) · [Converse](converse.md) · [Processor access](budget.md)
