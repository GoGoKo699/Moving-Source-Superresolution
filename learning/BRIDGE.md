# From a stationary image to a moving source

Use Mankei Tsang’s review [*Resolving starlight: a quantum perspective*](https://arxiv.org/pdf/1906.02064), arXiv:1906.02064v2, 25 February 2020. Sections I–V introduce the resolution problem, direct imaging and spatial mode demultiplexing. Read VI.G on two-photon measurements and VII.A on second moments. The section numbers below refer to that version.

The review explains why the choice of optical measurement matters. Here a measurement also has to work when the image center changes across the exposure. The [milestones](MILESTONES.md) connect the two questions.

## Translate the experiment

| In the review | In this project |
| --- | --- |
| Separation $`\theta`$ in Sec. III | Full physical separation $`d`$. The two offsets are $`\pm d/2`$. |
| Mean count $`N`$ in Eq. (3.2) | Exactly $`N`$ available photons, each with an announced time. |
| Gaussian point-spread function in Figs. 3–5 | The intensity has standard deviation $`\sigma`$. The wavefunction is its normalized square root. |
| Aligned mode sorter | Its center must be chosen from data. Every photon used to aim the sorter counts. |
| Fisher information for estimation | Two decision errors at a specified distance. Take the larger error in the worst case over paths. |

The distinction in the last row is important at zero separation. A sensitivity calculation around one known scene does not show that a single strategy controls both mistakes for all moving scenes.

## From light in a dark mode to a decision

Start with Fig. 5 and Sec. V. At a known center the point source is entirely in the fundamental mode. A small translation puts amplitude proportional to the displacement in the first derivative mode. Incoherence makes the two contributions add as probabilities. The sign cancels in intensity, but the squared displacement survives.

For the Gaussian in the [model](../science/model.md#the-optical-experiment), a correctly centered sorter gives the binary source a mean order $`d^2/(16\sigma^2)`$. With one centered source it gives zero. The probability that all $`N`$ orders vanish under the binary source is

```math
\exp[-Nd^2/(16\sigma^2)].
```

That is a direct test for a known center. Now miss the true center by $`a`$. The null contributes mean order $`a^2/(4\sigma^2)`$. An error of half the candidate separation reproduces the previous binary mean. The [pilot construction](../science/receivers.md#individual-photons-with-classical-feedforward) estimates a different center in each short time bin and subtracts the known part of the alignment noise.

## A three-photon calculation

Take a stationary single point. Use one position as the pilot and measure two later orders. The pilot error $`e`$ is Gaussian with variance $`\sigma^2`$. Given $`e`$, the two orders are independent, each with mean $`e^2/(4\sigma^2)`$. For their average order multiplied by $`4\sigma^2`$ and corrected by subtracting $`\sigma^2`$, conditional shot noise contributes $`2\sigma^4`$ to the variance. The conditional mean $`e^2-\sigma^2`$ contributes another $`2\sigma^4`$. Both holdout photons depend on the same pilot.

This gives $`4\sigma^4`$ in total. The [general calculation](../science/receivers.md#moments-in-one-bin) explains how increasing both the pilot and holdout counts reduces this cost. The [numerical checks](../verification/README.md) compute the moments a second way.

## What changes when photons can meet?

Read Sec. VI.G. A comparison of two photons can use their relative displacement without estimating an absolute position. A balanced beam splitter measures spatial antisymmetry when all other degrees of freedom match. With one moving point, the displacement between the two arrivals sets the false coincidence probability. The [pair test](../science/receivers.md#pair-interference) limits that displacement through the timestamps.

At this point two working receivers are available. To show that their difference is fundamental, the [converse](../science/converse.md) introduces two new ideas. First, randomize over allowed deterministic paths so that any single photon has the same state under both hypotheses. Second, follow the data record up to the moment just before each photon is selected for measurement. This counts exactly what earlier observations could teach the receiver about that photon's local path.

The [processor theorem](../science/budget.md) lets the receiver choose which photons enter joint processing. Follow the admission count along each history. The number held simultaneously can stay small even when the number admitted over the whole exposure is large.

## A final check on the assumptions

In Sec. VII.A, a width is a property of the image distribution. Here width can also come from unresolved motion. On an evenly spaced clock a single source can visit either apparent emitter independently at each sampling point if the allowed motion is large enough. Try drawing those visits, then compare with the [regular-grid proof](../science/README.md#why-an-evenly-spaced-clock-can-lose-information). That example explains why a path fixed before random arrivals is a meaningful physical restriction.

[Follow the 30 milestones](MILESTONES.md) · [Go to the theorem](../science/model.md#resolution-theorem)
