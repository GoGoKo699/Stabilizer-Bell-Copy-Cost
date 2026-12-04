#!/usr/bin/env python3
"""Compile a stabilizer commutation witness into pairs of generator labels."""

from argparse import ArgumentParser
from dataclasses import dataclass
from itertools import combinations
import json
from typing import Sequence


GeneratorLabel = tuple[int, ...]
StabilizerPair = tuple[GeneratorLabel, GeneratorLabel]
PENTAGON_GENERATORS = ("XIIZZI", "ZIZIXZ", "IZIIZX", "ZXXXZZ")


@dataclass(frozen=True)
class CopyPlan:
    """One pair of stabilizer labels for each input copy."""

    pairs: tuple[StabilizerPair, ...]
    affine_dimension: int
    minimum_certified: bool


def _encode_words(words: Sequence[str], qubit_count: int) -> list[tuple[int, int]]:
    """Return unsigned X and Z support masks and check generator independence."""
    operators = []
    basis = {}
    for word in words:
        word = word.strip().upper()
        if word.startswith(("+", "-")):
            word = word[1:]
        if len(word) != qubit_count or any(letter not in "IXYZ" for letter in word):
            raise ValueError("Each generator must give one I, X, Y or Z per qubit.")
        x_mask = 0
        z_mask = 0
        for qubit, letter in enumerate(word):
            if letter in "XY":
                x_mask |= 1 << qubit
            if letter in "ZY":
                z_mask |= 1 << qubit
        reduced = x_mask | (z_mask << qubit_count)
        while reduced and reduced.bit_length() in basis:
            reduced ^= basis[reduced.bit_length()]
        if not reduced:
            raise ValueError("The generator words must be independent.")
        basis[reduced.bit_length()] = reduced
        operators.append((x_mask, z_mask))
    return operators


def _solve_affine(
    equations: list[int], target_bits: list[int], dimension: int
) -> tuple[int, list[int]] | None:
    """Solve a binary affine system using integer masks for augmented rows."""
    augmented_bit = 1 << dimension
    rows = [
        row | (target_bit * augmented_bit)
        for row, target_bit in zip(equations, target_bits)
    ]
    pivots = []
    for column in range(dimension):
        column_bit = 1 << column
        pivot_row = len(pivots)
        selected = next(
            (index for index in range(pivot_row, len(rows)) if rows[index] & column_bit),
            None,
        )
        if selected is None:
            continue
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        for index, row in enumerate(rows):
            if index != pivot_row and row & column_bit:
                rows[index] ^= rows[pivot_row]
        pivots.append(column)

    if augmented_bit in rows:
        return None

    particular = 0
    for row, pivot in zip(rows, pivots):
        if row & augmented_bit:
            particular |= 1 << pivot

    pivot_columns = set(pivots)
    kernel = []
    for free in range(dimension):
        if free in pivot_columns:
            continue
        free_bit = 1 << free
        direction = free_bit
        for row, pivot in zip(rows, pivots):
            if row & free_bit:
                direction |= 1 << pivot
        kernel.append(direction)
    return particular, kernel


def _decompose(
    witness: int, coordinates: list[tuple[int, int]], generator_count: int
) -> list[tuple[int, int]]:
    """Peel off alternating rank-two pivots to obtain generator mask pairs."""
    matrix = [0] * generator_count
    for coordinate, (left, right) in enumerate(coordinates):
        if witness & (1 << coordinate):
            matrix[left] |= 1 << right
            matrix[right] |= 1 << left

    pairs = []
    while any(matrix):
        left = next(index for index, row in enumerate(matrix) if row)
        pivot_bit = matrix[left] & -matrix[left]
        right = pivot_bit.bit_length() - 1
        left_column = matrix[left]
        right_column = matrix[right]
        pairs.append((left_column, right_column))

        # Symmetric rows also give the columns. Adding this wedge clears the pivot.
        for index in range(generator_count):
            if left_column & (1 << index):
                matrix[index] ^= right_column
            if right_column & (1 << index):
                matrix[index] ^= left_column
    return pairs


def compile_protocol(
    generators: Sequence[str],
    targets: tuple[int, int],
    station_by_qubit: Sequence[int] | None = None,
    *,
    exact: bool = False,
) -> CopyPlan | None:
    """Compile a feasible witness or return None for an inconsistent system.

    Generators describe a known normalized stabilizer projector. Signs are
    irrelevant for the copy count and can be used when tracking outcome frames.
    Qubits are assigned to separate stations by default. Supply station_by_qubit
    to put multiple qubits at one station.

    By default the compiler uses binary elimination and alternating pivots.
    exact=True additionally tries up to 2**affine_dimension witnesses. The
    returned labels index the input generators from zero.
    """
    if station_by_qubit is None:
        if not generators:
            raise ValueError("Give station assignments when there are no generators.")
        qubit_count = len(generators[0].strip().lstrip("+-"))
        station_by_qubit = tuple(range(qubit_count))

    masks_by_station = {}
    for qubit, station in enumerate(station_by_qubit):
        if station < 0:
            raise ValueError("Station labels must be nonnegative.")
        masks_by_station[station] = masks_by_station.get(station, 0) | (1 << qubit)
    if len(targets) != 2 or targets[0] == targets[1] or any(
        target not in masks_by_station for target in targets
    ):
        raise ValueError("Targets must be two distinct stations holding input qubits.")

    operators = _encode_words(generators, len(station_by_qubit))
    coordinates = list(combinations(range(len(operators)), 2))
    equations = [0] * len(masks_by_station)
    for coordinate, (left, right) in enumerate(coordinates):
        x_left, z_left = operators[left]
        x_right, z_right = operators[right]
        overlap = (x_left & z_right) ^ (z_left & x_right)
        if overlap.bit_count() % 2:
            raise ValueError("The generator words must commute globally.")
        for row, station_mask in enumerate(masks_by_station.values()):
            if (overlap & station_mask).bit_count() % 2:
                equations[row] |= 1 << coordinate

    target_bits = [int(station in targets) for station in masks_by_station]
    affine = _solve_affine(equations, target_bits, len(coordinates))
    if affine is None:
        return None
    witness, kernel = affine
    pairs = _decompose(witness, coordinates, len(operators))

    if exact and len(pairs) > 1:
        # A Gray code traverses the affine space by changing one basis direction.
        for step in range(1, 1 << len(kernel)):
            changed = (step & -step).bit_length() - 1
            witness ^= kernel[changed]
            candidate = _decompose(witness, coordinates, len(operators))
            if len(candidate) < len(pairs):
                pairs = candidate
                if len(pairs) == 1:
                    break

    def generator_label(mask: int) -> GeneratorLabel:
        return tuple(index for index in range(len(operators)) if mask & (1 << index))

    labels = tuple(
        (generator_label(left), generator_label(right)) for left, right in pairs
    )
    return CopyPlan(labels, len(kernel), exact or not kernel or len(labels) == 1)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--generators",
        help="comma-separated Pauli words, defaulting to the two-pentagon example",
    )
    parser.add_argument("--targets", type=int, nargs=2, default=(0, 1))
    parser.add_argument(
        "--stations",
        help="comma-separated station label for each qubit, defaulting to separate stations",
    )
    parser.add_argument(
        "--exact",
        action="store_true",
        help="certify the copy minimum by enumerating up to 2^affine_dimension witnesses",
    )
    args = parser.parse_args()

    try:
        words = args.generators.split(",") if args.generators else PENTAGON_GENERATORS
        stations = tuple(map(int, args.stations.split(","))) if args.stations else None
        targets = tuple(args.targets)
        plan = compile_protocol(words, targets, stations, exact=args.exact)
    except ValueError as error:
        parser.error(str(error))

    if plan is None:
        print(json.dumps({"feasible": False}))
    else:
        print(
            json.dumps(
                {
                    "feasible": True,
                    "copy_count": len(plan.pairs),
                    "minimum_certified": plan.minimum_certified,
                    "affine_dimension": plan.affine_dimension,
                    "stabilizer_label_pairs": plan.pairs,
                }
            )
        )


if __name__ == "__main__":
    main()
