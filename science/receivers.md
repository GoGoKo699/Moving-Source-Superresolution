# Three receivers for a moving source

Consider the [model](model.md) with Gaussian intensity standard deviation
$`\sigma`$ and known candidate separation $`0\lt d\le \sigma`$.
All three receivers compare photons that arrived close together.
Pair interference measures how well their optical states overlap.
A receiver with classical feedforward estimates a local center and
measures spatial mode order around it. Direct imaging uses the
positions alone.

Write $`x=d/\sigma`$. Under the null let $`s=0`$ and under the alternative
let $`s=d/2`$. Each photon has a source position $`c(t)+\varepsilon s`$,
where the signs are independent and equally likely. All bounds below
are uniform in the allowed path. The letters $`C`$ and $`b`$ denote
positive numerical constants that can change between bounds.

## How many comparisons are available?

Fix $`\kappa=1/8`$. For $`L\gt 0`$, partition the time interval into
equal bins with

```math
J=\left\lceil\left(\frac{L}{\kappa d}\right)^{1/\alpha}\right\rceil,
\qquad w=1/J.
```

Use one bin if $`L=0`$. The variation of the centroid within any bin is
at most $`Lw^\alpha\le\kappa d`$. Given the arrival times, denote the
bin counts by $`m_j`$. We need two different counts of comparisons,

```math
P=\sum_j\lfloor m_j/2\rfloor,\qquad
W=\sum_j m_j(m_j-1),\qquad
M=\min\{N,N^2w\}.
```

Here $`P`$ counts disjoint pairs. The ordered pair count $`W`$ will set
the weights for the feedforward receiver. All three receivers declare
the null if there is no usable bin. We take $`N\ge 2`$.

Each unordered pair shares a bin with probability $`w`$. The indicators
are pairwise independent, even for two pairs sharing one photon, since
conditioning on the shared bin leaves both probabilities equal to
$`w`$. Hence

```math
\mu=\mathbb E W=N(N-1)w,\qquad
\mathrm{Var}(W)=2\mu(1-w),\qquad
\Pr(W\lt\mu/2)\le 8/\mu.
```

For disjoint pairs, a bin of size $`m\ge 2`$ gives at least $`m/3`$
pairs. Counting photons with at least one neighbor gives

```math
\mathbb E P\ge \frac N3\big[1-(1-w)^{N-1}\big]\ge b M.
```

The last inequality uses $`1-e^{-u}\ge (1-e^{-1})\min(1,u)`$.
If $`N\ge 2J`$, then $`P\ge (N-J)/2\ge N/4`$ deterministically.
Otherwise, the pair counts in distinct bins have nonpositive covariance.
Indeed, as one bin's count increases, the other bin has fewer remaining
independent draws, so its conditional expected pair count decreases.
An increasing and a decreasing function of the same count have
nonpositive covariance, as is seen by differencing two independent copies.
Using $`\lfloor m/2\rfloor^2\le m(m-1)/2`$ now gives
$`\mathrm{Var}(P)\le \mu/2\le M`$ in this case. Chebyshev's inequality
therefore gives $`\Pr(P\lt b M)\le C/M`$ for a suitable $`b`$.

From here on, all moments condition on the arrival times. Pairings and
sample splits use those times only.

## Pair interference

For each disjoint pair, measure the projector onto the antisymmetric
subspace. An ideal implementation overlaps the two photons in separate
input ports of a balanced beam splitter and records a coincidence.
It needs optical delay or storage, matching of the remaining degrees of
freedom and ideal output detection. Only two photons need interact.

The antisymmetric projector is $`(I-S)/2`$, where $`S`$ swaps the
two spatial states. On a pure product state the expectation of $`S`$
is the squared spatial overlap. For Gaussian inputs separated by
$`u`$ this overlap is $`e^{-u^2/(4\sigma^2)}`$ by Gaussian integration.
The coincidence probability is therefore

```math
p(u)=\frac{1-e^{-u^2/(4\sigma^2)}}{2}.
```

Under the null, $`|u|\le\kappa d`$, so the probability is at most
$`\kappa^2 x^2/8`$. Under the alternative, opposite signs occur half
the time and give $`|u|\ge (1-\kappa)d`$. Averaging over signs gives
the lower bound

```math
\frac14\left(1-e^{-(1-\kappa)^2x^2/4}\right)
\ge \frac{(1-\kappa)^2 x^2}{32}.
```

Declare the alternative if the coincidence fraction exceeds
$`x^2/64`$. Both mean gaps from this threshold are at least $`b x^2`$.
Under either hypothesis $`|u|\le (1+\kappa)d`$, so the variance of
each indicator is at most $`C x^2`$. Independence across disjoint
pairs gives conditional error at most $`C/(P x^2)`$ by Chebyshev.
Including the probability of too few pairs bounds each error by
$`C/(M x^2)`$.

## Individual photons with classical feedforward

In a bin of size $`m\ge 2`$, directly image the first
$`k=\lfloor m/2\rfloor`$ photons. Use their mean position $`a`$ as the
center for a Hermite–Gaussian mode sorter for the remaining
$`\ell=m-k`$ photons. This uses the announced times, a calibrated
Gaussian width, ideal position detection and a sorter that can be
recentered using classical data and can resolve every mode order.
Each photon is measured destructively. The pilot mean is the only
measurement result needed to set the later optics.

For a source at $`z`$, the translated Gaussian has amplitude
$`e^{-\beta^2/2}\beta^q/\sqrt{q!}`$ in order $`q`$, with
$`\beta=(z-a)/(2\sigma)`$, by the Hermite generating function.
Thus the measured order $`K`$ is Poisson with mean $`\beta^2`$.
Using the full order gives an exact squared displacement estimate
even when the pilot is noisy. Numbering photons within the bin by
arrival time, put $`Y_i=4\sigma^2 K_i`$ and use the bin statistic

```math
Z=\frac1\ell\sum_{i=k+1}^m Y_i-\frac{\sigma^2}{k}.
```

The subtraction removes the known contribution of imaging noise in
the pilot.

### Moments in one bin

Let $`\bar c`$ be the mean true centroid of the pilot photons and
$`e=a-\bar c`$ their mean measurement error. Write
$`V=\sigma^2+s^2`$. Each imaging error is the sum of independent
Gaussian noise and a random sign times $`s`$. It is symmetric with
variance $`V`$ and fourth moment $`3V^2-2s^4`$. Consequently

```math
\mathbb E e=0,\qquad
\mathbb E e^2=V/k,\qquad
\mathbb E e^4=3V^2/k^2-2s^4/k^3.
```

For the remaining photons put $`b_i=c(t_i)-\bar c`$. Let
$`\bar b`$ and $`B`$ be their averages of $`b_i`$ and $`b_i^2`$,
respectively. In particular $`\bar b^2\le B\le\kappa^2d^2`$.
Averaging first over Poisson order noise and then over the source sign
gives

```math
\begin{aligned}
\mathbb E(Y_i\mid e)&=(b_i-e)^2+s^2,\\
\mathrm{Var}(Y_i\mid e)&=4V(b_i-e)^2+4\sigma^2s^2.
\end{aligned}
```

The outcomes are independent given the pilot. The conditional mean of
$`Z`$ varies with the pilot through $`e^2-2\bar b e`$. These terms have
zero covariance by symmetry. Total expectation and variance yield

```math
\begin{aligned}
\mathbb E Z &= B+(1+1/k)s^2,\\
\mathrm{Var}(Z)
&=\frac4\ell\big[V(B+V/k)+\sigma^2s^2\big]\\
&\quad+\frac{2V^2}{k^2}-\frac{2s^4}{k^3}
      +\frac{4\bar b^2 V}{k}\\
&\le C\left(\frac{\sigma^4}{m^2}
              +\frac{\sigma^2 d^2}{m}\right).
\end{aligned}
```

Here $`k,\ell\ge m/3`$ and $`d\le\sigma`$. In a stationary bin under
the null, the variance decreases as the inverse square of the bin count.
This explains why a crowded bin can contribute more than its number
of disjoint pairs.

### Combining bins

Weight each usable bin by $`u_j=m_j(m_j-1)`$ and form
$`T=\sum_j u_j Z_j/W`$ over those bins. The statistics are independent
across bins. Since $`u_j^2/m_j^2\le u_j`$ and every usable
$`m_j\le\sqrt{2W}`$, summing the two variance terms gives

```math
\begin{aligned}
\mathrm{Var}(T)
&\le \frac C{W^2}\sum_j u_j(\sigma^4+m_j\sigma^2d^2)\\
&\le C\left(\frac{\sigma^4}{W}
            +\frac{\sigma^2d^2}{\sqrt W}\right).
\end{aligned}
```

Declare the alternative for $`T\gt d^2/8`$. Its mean is at most
$`\kappa^2d^2`$ under the null and at least $`d^2/4`$ under the
alternative. Write $`A=N^2w x^4`$. On $`W\ge\mu/2`$, Chebyshev
bounds each conditional error by $`C(A^{-1}+A^{-1/2})`$. The same
bound holds after averaging over the times, since $`8/\mu\le C/A`$.

## Direct imaging

Record every photon position with an ideal position detector.
For each disjoint pair use

```math
D=\frac12(X_i-X_j)^2-\sigma^2.
```

With $`\Delta=c(t_i)-c(t_j)`$, the imaging error moments above give

```math
\mathbb E D=s^2+\Delta^2/2,\qquad
\mathrm{Var}(D)=2V^2-s^4+2V\Delta^2\le C\sigma^4.
```

Declare the alternative when the pair average exceeds $`d^2/8`$.
Here $`|\Delta|\le\kappa d`$, so both mean gaps are at least
$`b d^2`$. Chebyshev and the bound on $`P`$ give each error at most
$`C/(M x^4)`$.

## Reading the bounds

The [converse](converse.md) treats the limits of these measurement
classes. For the constructions above, any fixed positive error target
is attained by taking the corresponding quantity sufficiently large.

| Receiver | Quantity controlling the error |
| --- | --- |
| Pair interference | $`\min(N,N^2w)(d/\sigma)^2`$ |
| Individual with feedforward | $`N^2w(d/\sigma)^4`$ |
| Direct imaging | $`\min(N,N^2w)(d/\sigma)^4`$ |

For fixed positive $`L,\sigma`$ and small $`d`$, the width $`w`$ is
of order $`(d/L)^{1/\alpha}`$. Equating each quantity to a constant
gives the following separation scales up to factors depending on
$`\alpha`$ and the error target. Define

```math
r_p=\left(\frac{\sigma^p L^{1/\alpha}}{N^2}\right)^{1/(p+1/\alpha)}.
```

Pair interference attains $`\max(\sigma N^{-1/2},r_2)`$.
Feedforward attains $`r_4`$. Direct imaging attains
$`\max(\sigma N^{-1/4},r_4)`$.
