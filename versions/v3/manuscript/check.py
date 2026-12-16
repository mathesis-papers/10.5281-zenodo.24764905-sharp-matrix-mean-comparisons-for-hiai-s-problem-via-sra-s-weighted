from itertools import product
from math import cos, hypot, sin


def rotate_diag(first, second, angle):
    cosine, sine = cos(angle), sin(angle)
    return (first * cosine**2 + second * sine**2,
            (first - second) * cosine * sine,
            first * sine**2 + second * cosine**2)


def eigenvalues(matrix):
    upper, offdiag, lower = matrix
    radius = hypot(upper - lower, 2 * offdiag)
    return ((upper + lower + radius) / 2, (upper + lower - radius) / 2)


def compare(weight, renyi_power, arith_power, diagonal_a, diagonal_b, angle):
    other = 1 - weight
    left, right = diagonal_a
    top, bottom = diagonal_b
    upper, offdiag, lower = rotate_diag(top**(weight * renyi_power),
                                        bottom**(weight * renyi_power), angle)
    sandwich = (upper * left**(other * renyi_power),
                offdiag * (left * right)**(other * renyi_power / 2),
                lower * right**(other * renyi_power))
    upper, offdiag, lower = rotate_diag(top**arith_power, bottom**arith_power, angle)
    mixture = (other * left**arith_power + weight * upper,
               weight * offdiag, other * right**arith_power + weight * lower)
    renyi = tuple(max(0, value)**(1 / renyi_power) for value in eigenvalues(sandwich))
    arithmetic = tuple(max(0, value)**(1 / arith_power) for value in eigenvalues(mixture))
    return renyi, arithmetic


def main():
    eigen_count = trace_count = obstruction_count = 0
    for weight, exponent, diagonal_a, diagonal_b, angle in product(
        [0.13, 0.37, 0.5, 0.8], [0.5, 1.2, 4, 8], [(1, 0.6), (3, 1.1)],
        [(1.3, 0.2), (2.2, 1)], [0, 0.04, 0.67, 1.2],
    ):
        endpoint = weight * (1 - weight) * exponent
        for power in [endpoint, 1.4 * endpoint]:
            renyi, arithmetic = compare(weight, exponent, power, diagonal_a, diagonal_b, angle)
            assert all(left <= right + 2e-9 for left, right in zip(renyi, arithmetic))
            eigen_count += 1
        renyi, arithmetic = compare(weight, exponent, 1, diagonal_a, diagonal_b, angle)
        assert sum(renyi) <= sum(arithmetic) + 2e-9
        trace_count += 1
    for weight, exponent, epsilon in product([0.17, 0.5, 0.79], [0.7, 4, 8], [0, 1e-10]):
        power = 0.67 * min(1, weight * (1 - weight) * exponent)
        diagonal = (1 + epsilon, epsilon)
        renyi, arithmetic = compare(weight, exponent, power, diagonal, diagonal, 0.08)
        assert renyi[0] > arithmetic[0] + 1e-5
        assert sum(renyi) > sum(arithmetic) + 1e-5
        obstruction_count += 1
    renyi, arithmetic = compare(0.5, 8, 1, (1, 0), (1, 0), 0.08)
    assert renyi[0] > arithmetic[0] + 1e-5
    assert sum(renyi) < sum(arithmetic) - 1e-5
    print(f'Finite two-by-two checks: {eigen_count} spectral comparisons, {trace_count} trace comparisons, '
          f'{obstruction_count} subcritical obstructions and one trace-without-spectral example.')


if __name__ == '__main__':
    main()
