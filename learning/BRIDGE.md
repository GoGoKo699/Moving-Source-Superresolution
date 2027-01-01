# From an aligned image to a moving source

Start with A. I. Lvovsky and colleagues, [*Passive optical superresolution at the quantum limit*](https://arxiv.org/html/2605.10767v2), arXiv:2605.10767v2, 15 September 2026. Section numbers follow the HTML edition. Use the review to understand how a small displacement reaches a detector. The [milestones](MILESTONES.md) add a clock, a motion bound and a budget for comparisons.

| Read in the review | Work out here |
| --- | --- |
| §2.2.1, localization | Square the wavefunction to recover the intensity standard deviation $`\sigma`$. |
| §2.2.2, separation | A full separation $`d`$ gives offsets $`\pm d/2`$. |
| §2.3, one versus two | Average the projectors for the two emitter positions with equal weights. Each photon draws its own emitter. |
| §3.4.1, centroid uncertainty | Ask how much of the signal a misplaced measurement axis can reproduce. |
| §2.1.2, hypothesis testing | Identify the two decision errors before choosing how to combine them. |

## From light in a dark mode to a decision

At a known centroid a single source occupies only the fundamental Gaussian mode. A small translation puts amplitude proportional to the displacement into the first derivative mode. Opposite offsets give the same probability there. For the Gaussian in the [model](../science/model.md#the-optical-experiment), the full spatial order has mean $`d^2/(16\sigma^2)`$ for either emitter. The chance of zero order on all $`N`$ photons under the binary source is

$$
\exp[-Nd^2/(16\sigma^2)].
$$

Now miss the true center by $`a`$. The single source contributes mean order $`a^2/(4\sigma^2)`$. An error of half the candidate separation reproduces the aligned binary mean. The [pilot construction](../science/receivers.md#individual-photons-with-classical-feedforward) estimates a separate center in each short time bin and subtracts the known part of the alignment noise. Every pilot uses a photon from the exposure.

## A three-photon calculation

Take a stationary single point. Use one position as the pilot and measure two later orders. The pilot error $`e`$ is Gaussian with variance $`\sigma^2`$. Given $`e`$, the two orders are independent, each with mean $`e^2/(4\sigma^2)`$. Multiply their average order by $`4\sigma^2`$ and subtract $`\sigma^2`$. Conditional shot noise contributes $`2\sigma^4`$ to the variance. The conditional mean $`e^2-\sigma^2`$ contributes another $`2\sigma^4`$. Both holdout photons depend on the same pilot.

The result is $`4\sigma^4`$ in total. The [general calculation](../science/receivers.md#moments-in-one-bin) explains how increasing both the pilot and holdout counts reduces this cost. The [numerical checks](../verification/README.md) compute the moments a second way.

## What changes when photons can meet?

A comparison measures relative displacement directly. For two pure packets separated by $`z`$, the probability of an antisymmetric outcome is half of one minus their squared overlap,

$$
f(z)=\frac{1-e^{-z^2/(4\sigma^2)}}{2}.
$$

When the center stays fixed, the emitter labels differ half the time under the alternative. The click probability is then $`f(d)/2`$. A moving point can generate false clicks. The [pair test](../science/receivers.md#pair-interference) controls them by selecting close timestamps.

The [resolution theorem](../science/model.md#resolution-theorem) asks how small a separation controls the larger of the two worst errors. Its [converse](../science/converse.md) can use different path distributions to bound the errors. Its [processor extension](../science/budget.md) counts all photons admitted to a joint processor, which can retain quantum information.

## How many clicks fit in a half-exposure budget?

Keep the $`N`$ independent uniform arrival times on $`[0,1]`$, all announced to the receiver. Fix one common path of speed bounded by $`L\gt0`$ before sampling. This time average the two correct-decision probabilities at that path, then take the worst path. Use singles and disjoint pairs with only classical information between measurements.

At $`d=4\sigma/\sqrt N`$, the stationary alternative clicks with probability $`(1-e^{-4/N})/4`$ per pair, about $`1/N`$. Pairing up to $`\lfloor N/2\rfloor`$ photons buys $`P=\lfloor N/4\rfloor`$ comparisons. Pair consecutive arrivals in time order. The mean squared gap is $`2/[(N+1)(N+2)]`$. Because the response averaged over labels is even in the drift, the cumulative change in click probabilities vanishes. Any click favors two sources. Silence has limiting probabilities one and $`e^{-1/4}`$, giving success $`1-e^{-1/4}/2`$.

Could the remaining singles guide better comparisons? The [pair budget proof](../science/pair-budget.md) uses one random path distribution under both hypotheses. It bounds how much information about a local displacement can be reused. Even adaptive choices leave at most one useful rare count per pair. With a cap of $`P`$ pairs the best success is $`1-e^{-P/N}/2+o(1)`$. Pairing only the first and third arrivals in each successive group of four also attains the limit with the same budget. Requiring every pair to span at least $`c/\sqrt N`$ in time for fixed $`c\gt0`$ forces a strict loss. Rank distance alone does not determine the time gap.

[Follow the 30 milestones](MILESTONES.md) · [Compare regular and random clocks](../science/README.md#why-an-evenly-spaced-clock-can-lose-information)

## How many exact timestamps offset a coarse camera clock?

Suppose the timestamp bin shrinks by a factor of two. Matching that improvement through the precisely timed sample requires four times as many exact timestamps, until the full photon count limits either route.

[Follow the argument](../science/partial-timing.md) · [Check the example](../verification/check_partial_timing.py)
