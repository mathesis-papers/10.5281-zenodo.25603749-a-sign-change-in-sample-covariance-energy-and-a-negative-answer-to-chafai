from fractions import Fraction
import json


def multiply(left, right):
    result = {}
    for left_power, left_value in left.items():
        for right_power, right_value in right.items():
            power = (left_power[0] + right_power[0], left_power[1] + right_power[1])
            result[power] = result.get(power, 0) + left_value * right_value
    return {power: value for power, value in result.items() if value}


def power(polynomial, exponent):
    result = {(0, 0): 1}
    for index in range(exponent):
        result = multiply(result, polynomial)
    return result


def subtract(left, right):
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, 0) - coefficient
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def determinant_product(dimension):
    large_left = {(0, 2): 1, (1, 1): 2, (2, 0): 1}
    small_left = {(2, 0): 1}
    large_right = {(0, 2): 1}
    zero = {}
    left_eigenvalues = [large_left] + [small_left] * (dimension - 1)
    right_eigenvalues = [large_right] + [zero] * (dimension - 1)
    product = {(0, 0): 1}
    for left in left_eigenvalues:
        for right in right_eigenvalues:
            product = multiply(product, subtract(left, right))
    return product




def characteristic(matrix):
    """Newton identities applied to an integer matrix."""
    d = len(matrix)
    power_matrix = [[int(i == j) for j in range(d)] for i in range(d)]
    traces = [0]
    coefficients = [1]
    for k in range(1, d + 1):
        power_matrix = [[sum(a*b for a,b in zip(row, col))
                         for col in zip(*matrix)] for row in power_matrix]
        traces.append(sum(power_matrix[i][i] for i in range(d)))
        numerator = -sum(coefficients[k-j] * traces[j] for j in range(1, k+1))
        assert numerator % k == 0
        coefficients.append(numerator // k)
    return coefficients


def sparse_checks():
    cases = 0
    for d in range(2, 13):
        for denominator in [d*d, 2*d*d, 3*d*d]:
            for m in range(d):
                # denominator times (diag(I_m,0) - p J), p = 1/denominator.
                matrix = [[denominator * int(i == j < m) - 1
                           for j in range(d)] for i in range(d)]
                if m == 0:
                    expected = [1, d] + [0]*(d-1)
                else:
                    expected = [1, d-denominator, -(d-m)*denominator]
                    for _ in range(m-1):
                        expected = [a-denominator*b for a,b in
                                    zip(expected+[0], [0]+expected)]
                    expected += [0]*(d-m-1)
                assert characteristic(matrix) == expected
                cases += 1
    return cases


def check():
    probability = Fraction(1, 256)
    common = 1 - probability
    assert common * (-1) + probability * 255 == 0
    assert (common + probability * 255**2) / 255 == 1
    assert common**8 >= 1 - 8 * probability
    assert common**18 >= 1 - 18 * probability
    upper = 2 - Fraction(5, 4) * common**8
    lower = common**18
    assert upper <= Fraction(101, 128)
    assert lower >= Fraction(119, 128)
    assert Fraction(119, 128) - Fraction(101, 128) == Fraction(9, 64)
    assert probability < Fraction(1, 112)
    for dimension in range(1, 13):
        determinant = determinant_product(dimension)
        expected_order = 2 * (dimension - 1)**2 + 1
        claimed = multiply(
            {(expected_order, 0): 1},
            multiply(
                {(0, 1): 2, (1, 0): 1},
                multiply(
                    power({(0, 1): 1, (1, 0): 1}, 2 * (dimension - 1)),
                    power({(2, 0): 1, (0, 2): -1}, dimension - 1),
                ),
            ),
        )
        assert determinant == claimed
        assert min(exponent[0] for exponent in determinant) == expected_order
        leading = {exponent[1]: coefficient for exponent, coefficient in determinant.items()
                   if exponent[0] == expected_order}
        assert leading == {4 * dimension - 3: 2 * (-1)**(dimension - 1)}
        assert max(exponent[0] for exponent in determinant) == 2 * dimension**2
    for dimension in range(2, 101):
        coefficient = Fraction(2 * (dimension - 1)**2 + 1, dimension**2)
        next_coefficient = Fraction(2 * dimension**2 + 1, (dimension + 1)**2)
        gap = Fraction(4 * dimension**2 - 2 * dimension - 3,
                       dimension**2 * (dimension + 1)**2)
        assert next_coefficient - coefficient == gap > 0
        penalty = 4 * (dimension**2 + 2 * dimension - 1)
        threshold = gap / penalty
        assert threshold > 0
        if dimension == 2:
            assert threshold == Fraction(1, 112)
            assert gap - penalty * probability == Fraction(9, 64)
    return {
        "matching_cases": sparse_checks(),
        "arithmetic": "exact integer and rational arithmetic",
        "centered_unit_variance_two_point_law": True,
        "coefficient_upper_n2": "101/128",
        "coefficient_lower_n3": "119/128",
        "coefficient_gap_lower": "9/64",
        "permissible_probability_n2": "0 < p < 1/112",
        "symbolic_determinant_dimensions": [1, 12],
        "rational_adjacent_gap_dimensions": [2, 100],
        "coverage": "The finite checks verify specialized determinant identities and rational bounds, and characteristic polynomials for all matching counts below d for d=2 through 12 and p=1/(j d²), j=1,2,3. The all-dimension statements and logarithmic asymptotics have written proofs in note.tex.",
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
