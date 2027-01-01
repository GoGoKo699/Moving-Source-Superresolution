# How many exact timestamps offset a coarse camera clock?

**With M precisely timed photons among N, the optimal separation for a moving Gaussian source has order max(σ/√N, min(Lh,σ/√M)) when the other arrivals reveal bins of width h.**

Fix a positive speed bound L, Gaussian intensity width σ and target worst-case error strictly between zero and one half. Consider N independent uniform arrival times in a unit exposure. The M addresses with exact times are selected independently of the times and the scene. For every other address the receiver only gets its [time bin](rounded-times.md) of width h, with 1/h integral. There is no hidden ordering. The unknown centroid path is fixed before the exposure, and the equally bright pair has known separation d. We study N growing and h tending to zero, allowing M to vary from zero to N. Take σ/√M as infinite at zero.

## Two ways to spend the photons

If the timing floor Lh is smaller than σ/√M, round even the exact times to bins. The [pair construction](rounded-times.md) works once d exceeds a sufficiently large multiple of both Lh and σ/√N. Otherwise keep just the M exact addresses. Here M diverges since h vanishes. Use the [bounded-speed receiver](receivers.md) on those M independent times at scale σ/√M. The two policies attain the displayed order. Both compare disjoint photon pairs.

## Could combining the records do better?

The stationary path at zero gives the usual all-photon obstruction. The squared fidelity of the two optical states is exp(−Nd²/(16σ²)) even with the complete timing record. A separation small compared with σ/√N therefore cannot meet the error target.

For the other obstruction use the [alternating sweeps](rounded-times.md). The single emitter traverses [−d,d] at constant speed in each bin and reverses between bins. The alternative centroid follows half that trajectory, plus the equiprobable source offset ±d/2 for each photon. Both motions obey the speed limit if 2d ≤ Lh. Conditional on any reported bin the two position distributions for that photon agree exactly. Their optical density operators agree too. Conditional independence persists because the two selected trajectories are fixed and the times are independent at the supplied addresses. Even conditioning on every exact timestamp leaves a common tensor factor on all coarse addresses.

At an exact time the distance between the single emitter and either member of the pair is at most d. The Gaussian squared overlap is at least exp(−d²/(4σ²)), also a lower bound against the mixture because the null is pure. Multiplying over M exact times gives a conditional trace distance at most

> √(1−exp(−Md²/(4σ²))).

The timing law is identical, so the same bound survives averaging. For d below a small multiple of both Lh and σ/√M even a joint detector fails. Together the two obstructions match the upper construction. Neither treats a selection rule based on optical measurements or a timestamp request made after seeing the bins.

For example, with h of order N^(−1/4), improving the power of N in the resolution requires more than order √N exact tags. Returning to the full N^(−1/2) scale costs a positive fraction of all tags.

## A reproducible check

Integrate the two swept intervals exactly. The first nine raw moments agree after averaging the source offsets. The density identity explains why all coarse optical observations agree. Run `python3 verification/check_partial_timing.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_partial_timing.py)
