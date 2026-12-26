# Thirty milestones for resolving a moving pair

The first 12 milestones build the optical and statistical language needed to describe one exposure. The next 18 follow the receivers, the limits on possible observations and the resource tradeoff. The second phase takes more space because constructing a test and ruling out every stronger test require different arguments.

Section numbers refer to Mankei Tsang’s [review](https://arxiv.org/pdf/1906.02064), version 2, as mapped in the [bridge](BRIDGE.md). Each entry names the earlier ideas it uses and a place to check the argument.

## Background and preliminaries

### M01 · What does the detector see from one point?

Distinguish a normalized spatial amplitude from its intensity. Recover the width of a position measurement by squaring the Gaussian. Start with Sec. I and the [optical experiment](../science/model.md#the-optical-experiment).

### M02 · What does incoherence remove?

Use M01 to form the equally weighted sum of two density operators. Explain why interference between the two candidate emitters is absent even when their images overlap. See Sec. V and the [input states](../science/model.md#the-optical-experiment).

### M03 · Why is the width sensitive to squared distance?

Use M02 to average two shifted position laws. Separate the optical variance from the variance of the source label. Relate Sec. VII.A to the [position statistic](../science/receivers.md#direct-imaging).

### M04 · What can a mode sorter detect?

Use M01–M02 to identify a mode with zero probability at perfect alignment. Relate translation amplitude to the probability of a nonzero order. See Secs. IV–V and the [aligned test](BRIDGE.md#from-light-in-a-dark-mode-to-a-decision).

### M05 · Why measure the whole order?

From M04, read the displaced Gaussian coefficients as a Poisson distribution. Recover the exact squared offset from its mean even for a poor alignment. See Sec. IV and the [individual receiver](../science/receivers.md#individual-photons-with-classical-feedforward).

### M06 · What does a coincidence measure?

Use M01–M02 to relate the swap expectation to squared overlap. Explain why two identical spatial photons have no antisymmetric component. See Sec. VI.G and [pair interference](../science/receivers.md#pair-interference).

### M07 · What information comes with the clock?

Use M02 to distinguish the time of a photon from its hidden emitter label. Explain conditioning on a fixed count and why the spatial state must survive labeling. Compare Sec. III with the [timing assumptions](../science/model.md#the-optical-experiment).

### M08 · What does a motion bound guarantee?

Use M07 to turn an upper bound on a time gap into one on displacement. Distinguish speed, Hölder continuity and a specified random motion law. Read the [experimental boundary](../science/README.md#experimental-boundary).

### M09 · Which errors define resolution?

Use M03, M04 and M08 to pose a two-decision experiment. Identify the path supremum and the time average, then explain why the order matters. Compare Secs. II–III with [receivers and risk](../science/model.md#receivers-and-risk).

### M10 · How does indistinguishability limit a test?

From M09, bound the sum of the two errors by comparing the same decision event under two laws. Connect the classical distance to the maximum allowed by the quantum states. See the [start of the converse](../science/converse.md).

### M11 · What may a receiver remember?

Use M05–M07 to distinguish a stored position estimate from a stored spatial state. Decide which resources are needed for an optical comparison after a delay. See Sec. VI.G and the [processor interface](../science/budget.md#interface-and-theorem).

### M12 · What must a fair comparison hold fixed?

Combine M08–M11. Specify the inputs, known quantities, photon count, risk and permitted measurements for all three receivers. Check against the [resolution theorem](../science/model.md#resolution-theorem) before comparing powers.

## Narrative and innovation

### M13 · How short must a bin be?

Use M08 and M12 to choose an interval whose largest centroid displacement is a small fraction of the tested separation. Explain the cost of making bins too short. See [comparison counts](../science/receivers.md#how-many-comparisons-are-available).

### M14 · Which pairs can actually interfere?

From M13, count disjoint pairs and ordered pairs in a bin. Explain why the counts grow differently in crowded bins and which count uses each photon once. See [the occupancy analysis](../science/receivers.md#how-many-comparisons-are-available).

### M15 · Do enough pairs occur reliably?

Use M14 to distinguish expected counts from a guarantee on error. Derive the covariance of two collision indicators that share one index. Contrast sparse and dense bins in the [count bounds](../science/receivers.md#how-many-comparisons-are-available).

### M16 · When is a coincidence convincing?

Combine M06 and M13–M15. Compare the largest false coincidence rate with the signal from opposite labels and place a threshold in the gap. Check the [pair test](../science/receivers.md#pair-interference).

### M17 · How much does the pilot cost?

Use M03, M05 and M13 to split one bin between position estimates and mode measurements. Identify the known noise to subtract and the source-dependent term that remains. See the [pilot statistic](../science/receivers.md#individual-photons-with-classical-feedforward).

### M18 · Why do two later measurements remain correlated?

Use M17 to condition on a shared pilot, then average over it. Recover both parts of the [three-photon variance](BRIDGE.md#a-three-photon-calculation) before reading the [general formula](../science/receivers.md#moments-in-one-bin).

### M19 · Why weight a crowded bin more heavily?

Combine M14–M15 with M18. Link the inverse-square null variance to the ordered pair count, then bound the extra signal-dependent variance. See [combining bins](../science/receivers.md#combining-bins).

### M20 · What changes if only positions are available?

Use M03, M14 and M16 to compare the fluctuations of squared position differences with the fluctuations of rare coincidences. Identify the extra power of squared separation in the [position test](../science/receivers.md#direct-imaging).

### M21 · What have the constructions established?

Use M16, M19 and M20 to solve three sufficient inequalities for separation. State what is still missing before any method can be called order optimal. See [reading the bounds](../science/receivers.md#reading-the-bounds).

### M22 · How can a single point imitate a pair?

Use M02, M08 and M10 to fold an interpolated angle into a uniform displacement. Verify the image law after adding either source sign. See [the two priors](../science/converse.md#matching-the-two-one-photon-laws).

### M23 · Which timestamps carry correlations?

From M13 and M22, draw a graph of shared random knots. Explain why an isolated vertex can be removed even before a joint observation. See [the collective bound](../science/converse.md#every-joint-measurement).

### M24 · What can one carefully aimed photon reveal?

Use M04, M10 and M22. Bound the variation of an outcome probability through the translated wavefunction and sum over outcomes. Explain the role of a near-dark outcome in [the one-measurement inequality](../science/converse.md#the-information-in-one-measurement).

### M25 · Why stop the record before a chosen label?

Combine M11, M23 and M24. Identify which earlier outcomes can inform the current knots after conditioning on the others. Account for an outcome-dependent order in [the stopped transcript](../science/converse.md#adaptive-order-and-classical-feedback).

### M26 · Where does the fourth power enter?

Use M24–M25 to separate the information gained about local motion from evidence gained about the hypothesis. Compare the two information costs with the bin weights in M19. Read the [adaptive bound](../science/converse.md#adaptive-order-and-classical-feedback).

### M27 · Which stationary limits remain unavoidable?

From M20–M21, M23 and M26, combine a known-center lower bound with the random-path obstruction. Locate the two smoothness transitions and the separate stationary case in [the theorem](../science/model.md#reading-the-powers).

### M28 · How much quantum processing is enough?

Use M11, M16 and M26. Follow a routed photon through the comparison with a centered input, then explain why the fidelity penalty accumulates only on admitted photons. Check the [processor budget](../science/budget.md).

### M29 · Can regular timing hurt?

Use M08, M15 and M22 to construct a single path through independent apparent emitter positions at regular times. Explain why choosing the same path after observing random times violates the experiment. See [the grid comparison](../science/README.md#why-an-evenly-spaced-clock-can-lose-information).

### M30 · Which resource changes the exponent?

Bring M21 and M27–M29 together in the [bounded-speed example](../science/README.md#a-worked-example-at-bounded-speed). Predict the resolution for three measurement classes and an intermediate admission budget. State which timing, alignment and storage assumptions make the prediction meaningful.

[Return to the scientific account](../science/README.md) · [Reproduce the checks](../verification/README.md)
