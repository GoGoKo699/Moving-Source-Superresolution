"""Deterministic numerical checks for the time-tagged Gaussian imaging model."""

from itertools import combinations_with_replacement, product
from math import (ceil, cos, exp, expm1, factorial, fsum, isclose, log,
                  log1p, pi, prod, sin, sinh, sqrt)
import unittest

KAPPA = 1 / 8
NORMAL = [(-sqrt(3), 1 / 6), (0, 2 / 3), (sqrt(3), 1 / 6)]


def grid(left, right, n):
    """Midpoints of n equal cells."""
    return [left + (right - left) * (i + 0.5) / n for i in range(n)]


def average(values):
    values = list(values)
    return fsum(values) / len(values)


def amplitude(x, center, sigma):
    return (2 * pi * sigma**2) ** (-0.25) * exp(-((x - center) / sigma) ** 2 / 4)


def swap_probability(gap, sigma):
    return -0.5 * expm1(-(gap / (2 * sigma)) ** 2)


def measured_moments(centers, separation, sigma):
    """Integrate the full pilot experiment over signs, readout noise and counts."""
    m = len(centers)
    k = m // 2
    r = m - k
    # Three-node normal quadrature is exact through degree five.
    mass, first, second = [], [], []
    for signs in product((-1, 1), repeat=m):
        x = [c + separation * s / 2 for c, s in zip(centers, signs)]
        for node, weight in NORMAL:
            pilot = average(x[:k]) + sigma * node / sqrt(k)
            rate = fsum(((y - pilot) / (2 * sigma)) ** 2 for y in x[k:])
            prob = weight * exp(-rate) / 2**m
            for total_order in range(60):
                z = 4 * sigma**2 * total_order / r - sigma**2 / k
                mass.append(prob)
                first.append(prob * z)
                second.append(prob * z**2)
                prob *= rate / (total_order + 1)
    mean = fsum(first)
    return fsum(mass), mean, fsum(second) - mean**2


def predicted_moments(centers, separation, sigma):
    """Condition on the common pilot error before taking the total variance."""
    k = len(centers) // 2
    r = len(centers) - k
    pilot_center = average(centers[:k])
    residuals = [c - pilot_center for c in centers[k:]]
    bias = average(x**2 for x in residuals)
    signal = separation**2 / 4
    v = (sigma**2 + signal) / k
    mean = bias + (1 + 1 / k) * signal
    count_noise = 4 * sigma**2 * (bias + signal + v) / r
    source_noise = 4 * signal * (bias + v) / r
    pilot_noise = 4 * average(residuals) ** 2 * v + 2 * v**2 - 2 * signal**2 / k**3
    return mean, count_noise + source_noise + pilot_noise


def fold(phase):
    return 1 - 4 * abs(phase % 1 - 0.5)


def interpolate(left, right, fraction):
    shortest = (right - left + 0.5) % 1 - 0.5
    return fold(left + fraction * shortest)


def rotated_measurement(x, sigma, angle):
    """Rotate HG0 and HG1, and group all remaining modes into one outcome."""
    z = x / (2 * sigma)
    weight = exp(-z**2)
    return (
        weight * (cos(angle) + z * sin(angle)) ** 2,
        weight * (z * cos(angle) - sin(angle)) ** 2,
        -expm1(-z**2) - weight * z**2,
    )


def adaptive_pair(d, sigma, binary):
    """Two photons at the same time, a limiting case of vanishing delay."""
    angles = (pi / 4, 0.31, -0.47, 0.0)
    tables = []
    for u in grid(-1, 1, 1024):
        positions = [d * (u + s) / 2 for s in (-1, 1)] if binary else [d * u]
        rows = []
        for angle in angles:
            outcomes = [rotated_measurement(x, sigma, angle) for x in positions]
            rows.append([average(column) for column in zip(*outcomes)])
        # Conditional on the trajectory the two source signs remain independent.
        tables.append([rows[0][i] * rows[i + 1][j] for i, j in product(range(3), repeat=2)])
    return [average(column) for column in zip(*tables)]


class ImagingChecks(unittest.TestCase):
    def close(self, actual, expected, tol=2e-11):
        self.assertTrue(isclose(actual, expected, abs_tol=tol, rel_tol=tol),
                        f"{actual:.14g} differs from {expected:.14g} at tolerance {tol:g}")

    def test_gaussian_projection_and_mode_number(self):
        sigma, origin = 1.37, -0.82
        dx = sigma / 100
        axis = [origin + sigma * u for u in grid(-14, 14, 2800)]
        base = [amplitude(x, origin, sigma) for x in axis]
        self.close(dx * fsum(p**2 for p in base), 1)
        self.close(dx * fsum((x - origin)**2 * p**2 for x, p in zip(axis, base)), sigma**2)
        for offset in (-1.8, 0, 0.23, 1.13):
            wave = [amplitude(x, origin + offset * sigma, sigma) for x in axis]
            previous, mode = [0.0] * len(axis), base
            rate = offset**2 / 4
            poisson = exp(-rate)
            for n in range(13):
                projection = dx * fsum(a * b for a, b in zip(mode, wave))
                self.close(projection**2, poisson)
                previous, mode = mode, [
                    ((x - origin) * h / sigma - sqrt(n) * old) / sqrt(n + 1)
                    for x, h, old in zip(axis, mode, previous)
                ]
                poisson *= rate / (n + 1)

    def test_antisymmetric_projection(self):
        sigma, n = 0.73, 240
        axis = grid(-12 * sigma, 12 * sigma, n)
        dx = 24 * sigma / n
        for gap in (0.0, 0.011, 0.39, 1.4):
            values = [(amplitude(x, 0.3, sigma), amplitude(x, 0.3 + gap, sigma))
                      for x in axis]
            integral = dx**2 / 4 * fsum((a * d - b * c)**2
                                        for a, b in values for c, d in values)
            self.close(integral, swap_probability(gap, sigma))
        # A moving centroid gives nonzero null clicks. Test both source labels.
        for d in (sigma / 100, sigma / 8, sigma):
            for delta in (0, -KAPPA * d, KAPPA * d):
                null = swap_probability(delta, sigma)
                binary = average(swap_probability(delta + (i - j) * d / 2, sigma)
                                 for i, j in product((-1, 1), repeat=2))
                self.assertLess(null, (d / sigma)**2 / 64)
                self.assertGreater(binary, (d / sigma)**2 / 64)

    def test_direct_pair_moments(self):
        sigma, d = 1.17, 0.71
        for offset in (0.0, KAPPA * d):
            for s in (0.0, d / 2):
                samples = []
                for i, j in product((-1, 1), repeat=2):
                    for (u, p), (v, q) in product(NORMAL, repeat=2):
                        gap = offset + (i - j) * s + sigma * (u - v)
                        samples.append((gap**2 / 2 - sigma**2, p * q / 4))
                mean = fsum(y * w for y, w in samples)
                var = fsum(w * (y - mean)**2 for y, w in samples)
                noise = sigma**2 + s**2
                self.close(mean, s**2 + offset**2 / 2)
                self.close(var, 2 * noise**2 - s**4 + 2 * noise * offset**2)
                self.assertEqual(mean > d**2 / 8, s > 0)

    def test_shared_pilot_and_count_variance(self):
        sigma, d, length = 0.83, 0.41, 0.57
        for alpha in (0.4, 1.0):
            bins = ceil((length / (KAPPA * d)) ** (1 / alpha))
            for m in (2, 3, 5, 8):
                times = grid(0, 1 / bins, m)
                centers = [1.7 + length * t**alpha for t in times]
                self.assertLessEqual(max(centers) - min(centers), KAPPA * d)
                for separation in (0.0, d):
                    mass, mean, var = measured_moments(centers, separation, sigma)
                    target, variance = predicted_moments(centers, separation, sigma)
                    self.close(mass, 1)
                    self.close(mean, target)
                    self.close(var, variance)
                    self.assertEqual(mean > d**2 / 8, separation > 0)

    def test_random_bin_occupancies(self):
        for n, bins in ((4, 7), (6, 4), (7, 2)):
            pairs, weights = [], []
            for labels in product(range(bins), repeat=n):
                counts = [labels.count(j) for j in range(bins)]
                pairs.append(sum(m // 2 for m in counts))
                weights.append(sum(m * (m - 1) for m in counts))
            mean = n * (n - 1) / bins
            self.close(average(weights), mean)
            self.close(average((w - mean)**2 for w in weights), 2 * mean * (1 - 1 / bins))
            self.close(average(pairs), n / 2 - bins * (1 - (1 - 2 / bins)**n) / 4)

    def test_pair_budget_and_silence(self):
        sigma = 1.37
        for n in range(16, 32):
            # One pair per complete quartet, with either rank gap.
            for gap in (1, 2):
                pairs = [(i, i + gap) for i in range(0, n - 3, 4)]
                labels = {i for pair in pairs for i in pair}
                self.assertEqual(len(labels), 2 * len(pairs))
                self.assertTrue(len(labels) <= n // 2 < len(labels) + 2)
            d = 4 * sigma / sqrt(n)
            for delta in (0, sigma / n, -3 * sigma / n):
                click = average(swap_probability(delta + (a - b) * d / 2, sigma)
                                for a, b in product((-1, 1), repeat=2))
                centered = -expm1(-4 / n) / 4
                self.assertLessEqual(abs(click - centered), delta**2 / (8 * sigma**2) + 1e-14)
                self.assertLessEqual(swap_probability(delta, sigma), delta**2 / (8 * sigma**2))
        for n in range(10_000_000, 10_000_004):
            # Opposite emitters give Poisson relative order with mean 2/n.
            click = 0.5 * exp(-2 / n) * sinh(2 / n)
            success = 1 - exp((n // 4) * log1p(-click)) / 2
            self.close(success, 1 - exp(-0.25) / 2, 1e-7)

    def test_uniform_rank_gaps(self):
        # Uniform spacings are exchangeable. The first one or two sum to
        # an order statistic. Integrate 2t times its binomial survival law.
        steps = 2048
        for n, gap in product((5, 8, 17, 31), (1, 2)):
            def integrand(t):
                survival = (1 - t)**n
                if gap == 2:
                    survival += n * t * (1 - t)**(n - 1)
                return 2 * t * survival
            moment = fsum((4 if i % 2 else 2) * integrand(i / steps)
                          for i in range(1, steps)) / (3 * steps)
            self.close(moment, gap * (gap + 1) / ((n + 1) * (n + 2)))

    def test_signed_knots_and_visits(self):
        sigma, amplitude_scale, speed = 1.3, 1.5, 14
        for n in (5, 12):
            height = 2 * sigma * amplitude_scale / sqrt(n)
            bins = int(speed / (2 * height))
            paths = list(product((-height, height), repeat=bins + 1))
            for path in paths:
                for a, b in zip(path, path[1:]):
                    self.assertLessEqual(bins * abs(b - a), speed)
            for t in (0, 0.25, 0.5, 0.9, 1):
                values = [(1 - t) * p[1] + t * p[2] for p in paths]
                self.close(average(values), 0)
                variance = average((v / height)**2 for v in values)
                self.close(variance, (1 - t)**2 + t**2)
                self.assertGreaterEqual(variance, 0.5)
            # Count every assignment by its sorted list of occupied cells.
            total = weighted = 0
            for cells in combinations_with_replacement(range(bins), n):
                counts = [cells.count(j) for j in range(bins)]
                multiplicity = factorial(n) // prod(factorial(c) for c in counts)
                loads = [a + b for a, b in zip([0] + counts, counts + [0])]
                self.assertEqual(sum(loads), 2 * n)
                total += multiplicity
                weighted += multiplicity * max(loads)
            self.assertEqual(total, bins**n)
            self.assertLessEqual(weighted / total, 2 * (n / bins + sqrt(n)))

    def test_rate_predictions_against_exact_expected_counts(self):
        # Fix sigma = 1 and L = kappa. Exponents in column order are for
        # pair interference, individual measurements, and direct imaging.
        profiles = [(1/8, 1/5, 1/6, 1/6), (1/4, 1/3, 1/4, 1/4),
                    (1/2, 1/2, 1/3, 1/4), (1, 1/2, 2/5, 1/4)]
        for alpha, *exponents in profiles:
            for receiver, exponent in enumerate(exponents):
                for n in (2**32, 2**40):
                    d = n**(-exponent)
                    bins = ceil(d**(-1 / alpha))
                    if receiver == 1:
                        weights = n * (n - 1) / bins
                        self.close(weights * d**4, 1, 0.002)
                    else:
                        pairs = n / 2 + bins * expm1(n * log1p(-2 / bins)) / 4
                        limit = (1 + exp(-2)) / 4 if exponent == alpha else 0.5
                        self.close(pairs * d**(2 if receiver == 0 else 4), limit, 0.002)

    def test_folded_paths_and_nonisolated_photons(self):
        d, length = 0.06, 0.71
        knots = [0.94, 0.08, 0.55, 0.13, 0.84, 0.02]
        self.close(interpolate(0.94, 0.08, 0.5), fold(0.01))
        for alpha in (0.42, 0.75, 1.0):
            spacing = (2 * d / length)**(1 / alpha)
            points = [((i + j / 24) * spacing, d * interpolate(a, b, j / 24))
                      for i, (a, b) in enumerate(zip(knots, knots[1:])) for j in range(24)]
            for t, x in points:
                self.assertLessEqual(abs(x), d + 1e-14)
                for s, y in points:
                    self.assertLessEqual(abs(x - y), length * abs(t - s)**alpha + 1e-14)
            # Condition on one timestamp and integrate over its boundary-truncated window.
            n, radius = 7, 2 * spacing
            def nearby(t):
                window = min(1, t + radius) - max(0, t - radius)
                return 1 - (1 - window)**(n - 1)
            expected = n * (2 * radius * average(nearby(t) for t in grid(0, radius, 4000))
                            + (1 - 2 * radius) * nearby(0.5))
            exact = n * (1 - (1 - 2 * radius)**n) - 2 * ((1 - radius)**n - (1 - 2 * radius)**n)
            self.close(expected, exact, 2e-8)
            self.assertLessEqual(expected, 4 * n * (n - 1) * spacing)

    def test_singleton_density_kernel(self):
        d, sigma = 0.59, 0.91
        # By circular invariance the signed increment is independent of the start.
        for delta, fraction in ((-0.44, 0.31), (0.24, 0.85)):
            positions = [interpolate(t, (t + delta) % 1, fraction) for t in grid(0, 1, 8192)]
            for x, y in ((0, 0), (-0.8, 0.6), (0.19, 1.1)):
                def kernel(center):
                    return amplitude(x, center, sigma) * amplitude(y, center, sigma)
                reference = average(kernel(z) for z in grid(-d, d, 8192))
                self.close(average(kernel(d * u) for u in positions), reference, 2e-8)
                self.close(average(kernel(d * (u + s) / 2) for u in positions
                                   for s in (-1, 1)), reference, 2e-8)

    def test_local_oscillation_bound(self):
        sigma = 1.1
        for d in (0.014, 0.18, 0.63):
            for angle in (0, 0.017, 0.23, pi / 4):
                rows = [rotated_measurement(x, sigma, angle) for x in grid(-d, d, 4096)]
                for row in rows:
                    self.close(fsum(row), 1)
                # Include endpoints, zeros and stationary points of each probability.
                extrema = [-d, 0, d]
                for a, b in ((cos(angle), sin(angle)), (-sin(angle), cos(angle))):
                    if b:
                        roots = [-a / b, (-a + sqrt(a*a + 4*b*b)) / (2*b),
                                 (-a - sqrt(a*a + 4*b*b)) / (2*b)]
                        extrema.extend(2 * sigma * z for z in roots if abs(2 * sigma * z) < d)
                values = [rotated_measurement(x, sigma, angle) for x in extrema]
                score = fsum((max(col) - min(col))**2 / average(ref)
                             for col, ref in zip(zip(*values), zip(*rows)))
                self.assertLessEqual(score, 4 * (d / sigma)**2 + 1e-8)

    def test_local_information_and_swap_at_zero_delay(self):
        sigma = 1.3
        local, joint = [], []
        for d in (sigma / 10, sigma / 20):
            p = adaptive_pair(d, sigma, False)
            q = adaptive_pair(d, sigma, True)
            self.close(fsum(p), 1)
            self.close(fsum(q), 1)
            local.append(fsum(a * log(a / b) for a, b in zip(p, q)))
            joint.append(-log(1 - swap_probability(d, sigma) / 2))
        # Halving d divides the leading KL terms by 16 and 4 respectively.
        self.close(local[0] / local[1], 16, 0.02)
        self.close(joint[0] / joint[1], 4, 0.002)


    def test_adaptive_admission_affinity(self):
        # Admit the first photon. Its order-zero outcome triggers an
        # individual readout; the complementary event admits photon two.
        # Resolve the first photon around a displaced center, allowing
        # the decision probabilities to differ between the two runs.
        for d in (0.2, 0.65, 1.0):
            for z1, z2, aim in product((-d, d / 2), (-d, d), (-0.37, 0.22)):
                p = exp(-(z1 - aim)**2 / 4)
                q = exp(-aim**2 / 4)
                second = exp(-z2**2 / 4)
                # On the identical individual branch the affinity is one.
                # On admission the processor measures about zero.
                same = sqrt(p * q)
                more = sqrt((1 - p) * (1 - q) * second)
                self.assertGreaterEqual(same + more + 1e-14, exp(-2 * d*d / 8))
                weighted = same * exp(d*d / 8) + more * exp(2 * d*d / 8)
                self.assertGreaterEqual(weighted + 1e-14, 1.0)

    def test_regular_grid_alias(self):
        # Enumerate every path through the signed grid locations.
        for n in (3, 5, 7):
            for alpha in (0.2, 0.5, 1.0):
                d = n**(-alpha)
                for signs in product((-1, 1), repeat=n):
                    path = [d * s / 2 for s in signs]
                    for i in range(1, n):
                        for j in range(i):
                            self.assertLessEqual(abs(path[i] - path[j]),
                                                 ((i-j)/n)**alpha + 1e-14)
                # A tensor-product spatial kernel at a nontrivial pair
                # of coordinates can be evaluated in two independent ways.
                def kernel(i, z):
                    return amplitude(i/5, z, 1) * amplitude(-i/7, z, 1)
                def multiply(values):
                    result = 1.0
                    for v in values:
                        result *= v
                    return result
                single = average(multiply(kernel(i, sign*d/2) for i, sign in enumerate(path))
                                 for path in product((-1, 1), repeat=n))
                pair = multiply((kernel(i, d/2)+kernel(i, -d/2))/2 for i in range(n))
                self.close(single, pair)


if __name__ == "__main__":
    unittest.main(verbosity=2)
