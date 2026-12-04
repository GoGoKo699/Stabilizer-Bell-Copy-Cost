"""Finite checks of the promise reduction and erased-graph example."""

from fractions import Fraction
from itertools import permutations, product
from math import prod
from random import Random


SURVIVING_EDGES = ((0, 4), (4, 5), (5, 1), (0, 3), (4, 2))


def det(a, b):
    return (((a & 1) * (b >> 1)) ^ ((a >> 1) * (b & 1))) & 1


def xor_sum(items):
    result = 0
    for item in items:
        result ^= item
    return result


def value(labels, coordinates):
    return xor_sum(labels[coordinate] for coordinate in coordinates)


def evaluate_forms(labels, forms):
    return tuple(det(value(labels, left), value(labels, right)) for left, right in forms)


def wire_pair_options():
    return [
        (p, r)
        for p, r in product(range(4), repeat=2)
        if det(1, p) == det(2, r) == det(p ^ r, 3) == 0
    ]


def wire_values(circuit, inputs, relaxed=False):
    values = list(inputs)
    for op, operands in circuit:
        if op == "zero":
            outcome = 0
        elif op == "one":
            outcome = 1
        elif op == "not":
            outcome = 1 ^ values[operands[0]]
        elif op == "xor":
            outcome = values[operands[0]] ^ values[operands[1]]
        else:
            left, right = operands
            outcome = 0 if relaxed else values[left] & values[right]
        values.append(outcome)
    if relaxed:
        values[-1] = 1
    return values


def make_forms(circuit, wires):
    forms = [((0,), (1,))]
    for wire in range(wires):
        p = 2 + 2 * wire
        forms += [((0,), (p,)), ((1,), (p + 1,)), ((p, p + 1), (0, 1))]
    for wire, (op, operands) in enumerate(circuit, 2):
        p = 2 + 2 * wire
        if op == "and":
            left, right = operands
            forms.append(((2 + 2 * left, 1), (3 + 2 * right, p)))
        else:
            check = (p,) + tuple(2 + 2 * node for node in operands)
            if op in ("one", "not"):
                check += (0,)
            forms.append((check, (1,)))
    forms.append(((2 + 2 * (wires - 1), 0), (1,)))
    return forms


def verify_instance(original):
    last_original = 1 + len(original)
    circuit = original + [("one", ()), ("and", (last_original, last_original + 1))]
    wires = 2 + len(circuit)
    forms = make_forms(circuit, wires)
    target = (1,) + (0,) * (len(forms) - 1)
    classical_sat = any(
        wire_values(circuit, inputs)[-1] for inputs in product(range(2), repeat=2)
    )
    rank_two_solutions = 0
    for pairs in product(wire_pair_options(), repeat=wires):
        labels = [1, 2] + [item for pair in pairs for item in pair]
        rank_two_solutions += evaluate_forms(labels, forms) == target
    assert bool(rank_two_solutions) == classical_sat

    values = wire_values(circuit, [0, 0], relaxed=True)
    first_labels = [1, 2] + [label for bit in values for label in (bit, 2 * bit)]
    colors = [1] * wires
    for output, (op, operands) in enumerate(circuit, 2):
        if op != "and":
            continue
        source, second = operands
        error = values[source] * values[second] ^ values[output]
        colors[output] = (
            next(color for color in (1, 2, 3) if color != colors[source])
            if error else colors[source]
        )
    second_labels = [0, 0] + [label for color in colors for label in (color, 0)]
    first = evaluate_forms(first_labels, forms)
    second = evaluate_forms(second_labels, forms)
    assert tuple(a ^ b for a, b in zip(first, second)) == target
    return classical_sat


def enumerate_circuits():
    two_input_choices = list(product(range(2), repeat=2))
    first_gate_choices = {
        "zero": [()],
        "one": [()],
        "not": [(0,), (1,)],
        "xor": two_input_choices,
        "and": two_input_choices,
    }
    next_gate_choices = [(2, 0), (2, 1), (0, 2), (1, 2), (2, 2)]
    cases = []
    for op0, choices0 in first_gate_choices.items():
        for operands0 in choices0:
            first_gate = (op0, operands0)
            cases.append([first_gate, ("not", (2,))])
            for op1, operands1 in product(("xor", "and"), next_gate_choices):
                cases.append([first_gate, (op1, operands1)])
    sat_count = sum(verify_instance(circuit) for circuit in cases)
    print(f"Promise reduction: {len(cases)} circuits checked, {sat_count} SAT")


def graph_sign(bits, x, y):
    exponent = sum(bits[u] * bits[v] for u, v in SURVIVING_EDGES)
    exponent += x * bits[3] + (x ^ y) * bits[2] + y * bits[1]
    return (-1) ** exponent


def multiply_matrices(left, right):
    return [
        [sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def diagonal(values):
    return [[values[0], 0], [0, values[1]]]


def verify_graph_formula():
    rng = Random(719)
    # Leave out all normalization factors on both sides.
    hadamard = [[1, 1], [1, -1]]
    for _ in range(40):
        bras = {
            j: [complex(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(2)]
            for j in range(2, 6)
        }
        w4, w5 = (diagonal(bras[j]) for j in (4, 5))

        def leaf(j, bit):
            first, second = bras[j]
            signed = (-1) ** bit * second
            return diagonal([first + signed, first - signed])

        for x, y in product(range(2), repeat=2):
            amplitudes = [[0, 0], [0, 0]]
            for bits in product(range(2), repeat=6):
                coefficient = prod(bras[j][bits[j]] for j in range(2, 6))
                amplitudes[bits[0]][bits[1]] += graph_sign(bits, x, y) * coefficient
            expected = leaf(3, x)
            for factor in (hadamard, w4, leaf(2, x ^ y), hadamard, w5, hadamard,
                           diagonal([1, (-1) ** y])):
                expected = multiply_matrices(expected, factor)
            assert amplitudes == expected
    print("Erased graph: direct 64-coordinate amplitudes match all 160 matrices")


def gaussian_product(values):
    """Multiply real-imaginary integer pairs without floating-point arithmetic."""
    real, imag = 1, 0
    for other_real, other_imag in values:
        real, imag = real * other_real - imag * other_imag, real * other_imag + imag * other_real
    return real, imag


def determinant_gaussian(matrix):
    real, imag = 0, 0
    for permutation in permutations(range(4)):
        inversions = sum(
            permutation[i] > permutation[j] for i in range(4) for j in range(i + 1, 4)
        )
        term_real, term_imag = gaussian_product(matrix[i][permutation[i]] for i in range(4))
        sign = (-1) ** inversions
        real += sign * term_real
        imag += sign * term_imag
    return real, imag


def verify_non_pauli_target():
    bloch_vectors = ((-4, -4, -4, 7), (-11, 11, -3, 16),
                     (11, 11, 3, 16), (3, -11, -11, 16))
    effects = [
        [[(d + c, 0), (a, -b)], [(a, b), (d - c, 0)]]
        for a, b, c, d in bloch_vectors
    ]
    denominator = 4 * 64 * prod(2 * d for _, _, _, d in bloch_vectors)
    helper_bits = list(product(range(2), repeat=4))
    target_bits = list(product(range(2), repeat=2))

    # The effect enters transposed in the computational-basis contraction.
    joint_effect_transpose = [
        [gaussian_product(effects[j][b[j]][a[j]] for j in range(4)) for b in helper_bits]
        for a in helper_bits
    ]
    signs_by_error = [
        [[graph_sign(t + b, x, y) for b in helper_bits] for t in target_bits]
        for x, y in product(range(2), repeat=2)
    ]
    target = []
    for i in range(4):
        row = []
        for j in range(4):
            real, imag = 0, 0
            for signs in signs_by_error:
                for a, effect_row in enumerate(joint_effect_transpose):
                    for b, (effect_real, effect_imag) in enumerate(effect_row):
                        sign = signs[i][a] * signs[j][b]
                        real += sign * effect_real
                        imag += sign * effect_imag
            row.append((real, imag))
        target.append(row)
    trace_real = sum(target[i][i][0] for i in range(4))
    trace_imag = sum(target[i][i][1] for i in range(4))
    assert trace_imag == 0 and Fraction(trace_real, denominator) == Fraction(1, 16)
    partial_transpose = [
        [target[2 * (i // 2) + j % 2][2 * (j // 2) + i % 2] for j in range(4)]
        for i in range(4)
    ]
    determinant_real, determinant_imag = determinant_gaussian(partial_transpose)
    assert determinant_imag == 0
    determinant = Fraction(determinant_real, trace_real ** 4)
    assert determinant == -Fraction(766691953033, 5279854836580352)
    print(f"Non-Pauli readout: exact partial-transpose determinant {determinant}")


if __name__ == "__main__":
    enumerate_circuits()
    verify_graph_formula()
    verify_non_pauli_target()
