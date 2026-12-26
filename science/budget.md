# How many photons need coherent processing?

A pair measurement uses only two photons at once. To repeat it across an exposure, a receiver must be able to send enough photons to the interferometer. This distinction matters when quantum storage or routing is scarce.

## Interface and theorem

Use the [same experiment and risk](model.md). At each step the receiver chooses an unused photon using classical information, including all arrival times. It may either measure that photon individually or send it to a persistent quantum processor. The processor may keep arbitrary quantum memory, act on it between arrivals, report classical outcomes and make a final joint decision. Its instruments can depend on the classical history. The individual apparatus has only classical inputs besides its one photon and only classical outputs. It has no entanglement or quantum connection to the processor or other apparatus.

Impose a hard limit of $`B`$ photons sent to the processor on every history. Routing is a classical choice made before touching that photon. No partly measured photon can be sent later. The budget counts total admissions, with no constraints on gate counts or simultaneous memory size. A joint measurement on a batch of admitted photons can be implemented by storing them successively.

For fixed $`L\gt0`$ and the other parameters of the [resolution theorem](model.md), uniformly over integers $`0\le B\le N`$, the fixed-error separation scale is

```math
D_B=\max\{D_Q,\min\{D_A,\sigma/\sqrt B\}\}.
```

Here $`\sigma/\sqrt0=+\infty`$. At bounded speed, increasing the budget beyond order $`N^{4/5}`$ starts to improve the individual scale. Order $`N`$ admissions are necessary and sufficient to attain the joint scale. The statement concerns orders up to constants.

## Sufficiency by choosing a receiver

One option is to use [individual feedforward](receivers.md#individual-photons-with-classical-feedforward) alone. The second option selects up to $`\lfloor B/2\rfloor`$ disjoint within-bin pairs from the full schedule. Both photons of each selected pair count against the budget. Select pairs by time alone, then apply the [coincidence test](receivers.md#pair-interference).

Write $`\delta=d/\sigma`$ and use the bin width $`w`$ of that test. With failure probability at most $`C/\min(N,N^2w)`$, the number of usable pairs after the cap is at least a constant times $`\min(B,N,N^2w)`$ for $`B\ge2`$. The test succeeds at the target error if this minimum times $`\delta^2`$ is sufficiently large. Its sufficient scale is $`\max(D_Q,\sigma/\sqrt B)`$. Choose the better of the two sufficient scales. Since $`D_Q\le D_A`$ for all sufficiently large $`N`$, this gives the displayed law. For $`B\le1`$ the individual option suffices.

## Replacing the admitted photons

Use the [matched motion priors](converse.md#matching-the-two-one-photon-laws). Fix the times, knots and all source signs, so the inputs are a product and each position satisfies $`|z_i|\le d`$. Compare the real strategy with a modified one. Whenever it admits a photon, the modified strategy replaces that input by $`|\psi_0\rangle`$. It leaves individual measurements alone. Both strategies use the same rules on each common classical history, even though those histories can have different probabilities.

Use root fidelity $`f(\rho,\tau)=\|\sqrt\rho\sqrt\tau\|_1`$ on subnormalized states. At a history $`u`$ let $`\rho_u,\tau_u`$ be the two states of the processor, including the respective probability weights of reaching that history. Three properties suffice.

1. Root fidelity is multiplicative under tensor products.
2. It cannot decrease under a common trace-preserving operation, by the purification characterization. For subnormalized inputs, normalize first and multiply by the geometric mean of the traces.
3. Recording an instrument's outcome in orthogonal sectors makes root fidelity the sum of the child fidelities, by the block diagonal square root. For continuous records this is the integral of the same expression against a common dominating measure, for example the sum of the two outcome laws. The densities include the probability weights.

At an individual action the same input and instrument are used at each common history, so the sum of child fidelities is at least the parent fidelity. At an admission, before the common instrument the new input pair supplies a factor

```math
|\langle\psi_0|\psi_{z_i}\rangle|
=e^{-z_i^2/(8\sigma^2)}\ge e^{-\delta^2/8}.
```

This comparison conditions on the full positions only for the proof. It does not give them to the strategy. Let $`b(u)`$ count admissions along a history. By the preceding one-step bounds the sum or integral

```math
\sum_u \exp[b(u)\delta^2/8] f(\rho_u,\tau_u)
```

cannot decrease from its initial value one as steps are refined. Pad early stopping by identity actions. Classical communication and processor operations between inputs can be included in each instrument. Include the processor’s final readout as a common instrument and retain its classical result. Since $`b(u)\le B`$, the final classical affinity is at least $`e^{-B\delta^2/8}`$. Cauchy–Schwarz applied to the difference of the square roots of the two laws gives

```math
\mathrm{TV}(\text{real},\text{modified})
\le\sqrt{1-e^{-B\delta^2/4}}\le\sqrt B\,\delta/2.
```

This also bounds the distance after averaging over the latent variables. Accumulating one trace-distance error per admission would give a weaker linear dependence on $`B`$.

## Why classical feedback cannot compensate

Given its history, the modified processor acts on known dummy inputs. Its conditional state and outcome probabilities are determined by that history and the strategy. Thus its reports can be sampled using classical randomness, regardless of computational cost. Replace admissions by trivial local measurements and use the same classical decision rule. The resulting policy falls within the [adaptive converse](converse.md#adaptive-order-and-classical-feedback).

The triangle inequality, paying once under each hypothesis, now gives

```math
\mathrm{TV}(P_0,P_1)
\le \sqrt B\,\delta+
8\delta^2N\sqrt{\min(1,h)},
\qquad h=(2d/L)^{1/\alpha}.
```

For $`d`$ below a sufficiently small multiple of both $`\sigma/\sqrt B`$ and $`D_A`$, this excludes the target error. Every strategy is also a joint measurement, which separately forces $`D_Q`$. Together these give the claimed maximum. The proof allows a receiver to use promising early results to decide **which** photons to admit. A bound only for a preselected subset would miss that freedom.

[Experiment](model.md) · [Physical consequences](README.md)
