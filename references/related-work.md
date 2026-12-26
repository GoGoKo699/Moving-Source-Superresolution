# Related work

The [resolution theorem](../science/model.md) asks how small a separation
can be detected at fixed error when one unknown centroid path governs the
whole exposure. The path satisfies a Hölder bound and is fixed before the
random arrival times are drawn. The comparison holds the optical model and
photon budget fixed while changing which measurements the receiver can make.

## Spatial measurements and alignment

[Tsang, Nair and Lu (2016)](https://doi.org/10.1103/PhysRevX.6.031033)
derive the Poisson law for Hermite–Gaussian mode order in the aligned
Gaussian model, Eq. (4.5). [Lu et al. (2018)](https://doi.org/10.1038/s41534-018-0114-y)
study one-source versus two-source detection. For a known common center
and Gaussian response, their Table 1 gives a conditional Chernoff exponent
quadratic in separation for binary mode sorting and quartic for direct
imaging. This distinction matters here. Direct imaging records positions,
while an individual photon can also be measured in a spatial mode basis.

[Grace et al. (2020)](https://doi.org/10.1364/JOSAA.392116) simulate a
two-stage receiver that uses positions to align a binary mode sorter for
an object at an unknown location. [Schlichtholz (2025)](https://doi.org/10.1063/5.0252056)
studies the Fisher information of a periodically realigned mode sorter
under Brownian motion. Our [individual receiver](../science/receivers.md#individual-photons-with-classical-feedforward)
estimates a center in each occupied time bin with at least two photons.
It uses the full mode order and accounts for the common error from the
pilot photons. All pilots come out of the same exposure.

## Comparing photons coherently

[Parniak et al. (2018)](https://doi.org/10.1103/PhysRevLett.121.250503)
demonstrate Hong–Ou–Mandel interference with spatially resolved detection
for joint estimation of separation and centroid.
[de Almeida, Lewenstein and Skotiniotis (2025)](https://doi.org/10.1103/9w4p-5d9j) use permutation
symmetry to estimate the purity of repeated copies of a mixture.
Here even two photons from a single source can have different spatial
states. The [pair test](../science/receivers.md#pair-interference) uses
arrival times to bound the resulting false coincidences.

[Sirotin et al. (2026, preprint)](https://arxiv.org/abs/2611.05868)
compare stored photons to suppress correlated phase disturbances. Their
common-phase model refreshes the screen independently between pairs and
admits a bound for measurements with positive partial transpose. In the
separate turbulence example in Fig. 4, they average local
Fisher information for binary-source separation over consecutive Poisson
arrival gaps under a Gaussian atmospheric model. Here the disturbance is
a one-dimensional translation. The [converse](../science/converse.md)
lower-bounds worst-case testing error over the allowed paths, including
for individual receivers that use past outcomes to choose the next photon.

## Random times and position measurements

[Shen et al. (2020)](https://doi.org/10.1214/20-AOS1944) find a minimax
mean squared error of order
$`\max\{N^{-1},N^{-8\alpha/(4\alpha+1)}\}`$ for estimating constant
variance with a Hölder regression mean and random design. In direct
imaging the binary source increases the conditional variance by
$`d^2/4`$. Taking the fourth root of their squared-error rate gives the
same powers as our position-only separation scale. The optical hypotheses
specify the entire error distribution, including the two shifted Gaussian
components under the alternative. We therefore prove the testing lower
bound within this family.

## Earlier project results

- **[Quantum Imaging Timing](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/science/receiver.md)**
  uses the same spatial SWAP measurement on disjoint pairs. It averages
  the response over Brownian increments with a known diffusion coefficient.
  Its [joint-measurement bound](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/science/collective-converse.md)
  uses Gaussian fidelity and the Brownian precision matrix. Here the
  motion distributions used in the proof match the one-photon states
  exactly, leaving information in correlations between nearby times.
- **[Quantum Imaging Calibration](https://github.com/GoGoKo699/Quantum-Imaging-Calibration/blob/d9087c70d4b1a9f7e8dcca631ccac922d9879a3e/science/model-and-results.md)**
  compares joint detection with direct imaging for independent Gaussian
  jitter of unknown variance and a known centroid. This project also
  bounds adaptive individual measurements and has no calibration sample.
- **[Quantum Superresolution Memory](https://github.com/GoGoKo699/Quantum-Superresolution-Memory/blob/86bb6b5ff003d04b2659218c6d0e7f0fd32edbca/science/converse.md)**
  bounds the success probability when only a classical message connects
  two halves of an exposure in a test between two static binary scenes.
  Here the comparison concerns separation exponents for one versus two
  moving sources. Determining the smallest memory that attains the pair
  exponent lies outside the scope of this comparison.

The [BibTeX bibliography](references.bib) lists the research papers.

## Adaptive pairs with a speed bound

The [pair budget theorem](../science/pair-budget.md) uses the [posterior comparison](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/c1a6c9d01c78a2d1d3ad2c71ea7d25f33e274bc8/science/redraw.md) and [spatial order reduction](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/c1a6c9d01c78a2d1d3ad2c71ea7d25f33e274bc8/science/limit.md) from Superresolution Block Size. That work assumes Brownian motion on a regular clock. A bounded-speed path sampled at random times calls for a different construction. Here a knot can influence a growing number of observations, and both hypotheses must use the same prior. The [adaptive proof](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/eab9df568f261d91627ef57242f35b3cb159fdea/science/lipschitz.md) controls that reuse.
