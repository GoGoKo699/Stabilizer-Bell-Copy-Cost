"""Finite checks for Bell localization in the two-pentagon erasure example."""

from itertools import combinations, product

import numpy as np


EDGES = ((0, 3), (0, 4), (1, 5), (1, 7), (2, 4), (2, 6),
         (2, 7), (3, 6), (4, 5))
N = 8
LOSSES = (6, 7)
PAULI = (
    np.eye(2),
    np.array([[0, 1], [1, 0]]),
    np.diag([1, -1]),
    np.array([[0, -1j], [1j, 0]]),
)


def graph_pauli(selection):
    """Return Pauli factors 0=I, 1=X, 2=Z, 3=Y without their global sign."""
    factors = [(selection >> site) & 1 for site in range(N)]
    for a, b in EDGES:
        factors[a] ^= 2 * ((selection >> b) & 1)
        factors[b] ^= 2 * ((selection >> a) & 1)
    return tuple(factors)


def anti_support(first, second):
    return sum(1 << site for site, (p, q) in enumerate(zip(first, second))
               if p and q and p != q)


def graph_state():
    amps = np.empty((2,) * N)
    for bits in product((0, 1), repeat=N):
        exponent = sum(bits[a] * bits[b] for a, b in EDGES)
        amps[bits] = (-1) ** exponent / 2 ** (N / 2)
    return amps


def all_localization_branches(state, survivors, first, second, targets):
    """Project only the specified surviving helpers, retaining lost purifiers."""
    plan = {
        site: first[site] or second[site]
        for site in survivors if site not in targets
    }
    sites = sorted(site for site, axis in plan.items() if axis)
    bases = {site: np.linalg.eigh(PAULI[plan[site]])[1] for site in sites}
    output = []
    for outcomes in product((0, 1), repeat=len(sites)):
        axes = list(range(N))
        branch = state
        for site, outcome in zip(sites, outcomes):
            index = axes.index(site)
            branch = np.tensordot(bases[site][:, outcome].conj(), branch,
                                  axes=(0, index))
            axes.pop(index)
        branch = branch.transpose(*(axes.index(t) for t in targets),
                                  *(j for j, s in enumerate(axes) if s not in targets))
        regions = branch.reshape(4, -1)
        density = regions @ regions.conj().T
        weight = np.trace(density).real
        if weight < 1e-12:
            continue
        values, vectors = np.linalg.eigh(density / weight)
        assert np.allclose(values, [0, 0, 0, 1])
        coefficient = vectors[:, -1].reshape(2, 2)
        assert np.allclose(coefficient @ coefficient.conj().T, np.eye(2) / 2)
        output.append((weight, coefficient))
    assert np.isclose(sum(weight for weight, _ in output), 1)
    return output


def binary_rank(rows):
    basis = {}
    for row in rows:
        while row:
            col = row.bit_length() - 1
            if col not in basis:
                basis[col] = row
                break
            row ^= basis[col]
    return len(basis)


def verify_hierarchy():
    """Check the rank and global commutation of several full-rank families."""
    for copies in range(2, 8):
        dimension = 2 * copies
        coordinates = list(combinations(range(dimension), 2))
        matches = {(idx, idx + 1) for idx in range(0, dimension, 2)}
        expected = sum(1 << j for j, edge in enumerate(coordinates) if edge in matches)
        pairs = [(1 << i, 1 << j) for i, j in coordinates if (i, j) not in matches]
        for idx in range(0, dimension - 2, 2):
            pairs.append(((1 << idx) | (1 << (idx + 2)),
                          (1 << (idx + 1)) | (1 << (idx + 3))))
        forms = []
        for left, right in pairs:
            def local_anticommutator(i, j):
                return (((left >> i) & 1) & ((right >> j) & 1)) ^ (
                    ((left >> j) & 1) & ((right >> i) & 1)
                )

            forms.append(sum(
                local_anticommutator(i, j) << coord
                for coord, (i, j) in enumerate(coordinates)
            ))
        assert binary_rank(forms) == len(coordinates) - 1
        assert all((form & expected).bit_count() % 2 == 0 for form in forms)
        assert binary_rank([factor for pair in pairs for factor in pair]) == dimension
        matrix_rows = [1 << (idx ^ 1) for idx in range(dimension)]
        assert binary_rank(matrix_rows) == dimension


def verify_non_pauli_branch(state):
    """Evaluate the four-helper effects directly on the graph amplitudes."""
    bloch = (
        (-4 / 7, -4 / 7, -4 / 7),
        (-11 / 16, 11 / 16, -3 / 16),
        (11 / 16, 11 / 16, 3 / 16),
        (3 / 16, -11 / 16, -11 / 16),
    )
    effect = np.array([[1]])
    for x, y, z in bloch:
        local = (PAULI[0] + x * PAULI[1] + y * PAULI[3] + z * PAULI[2]) / 2
        assert np.all(np.linalg.eigvalsh(local) > 0)
        effect = np.kron(effect, local)
    amplitudes = state.reshape(4, 16, 4)
    density = np.einsum("ail,ji,bjl->ab", amplitudes, effect, amplitudes.conj())
    probability = np.trace(density).real
    assert np.isclose(probability, 1 / 16)
    partial_transpose = (density / probability).reshape(2, 2, 2, 2).transpose(0, 3, 2, 1)
    partial_transpose = partial_transpose.reshape(4, 4)
    assert np.isclose(np.linalg.det(partial_transpose), -766691953033 / 5279854836580352)
    return np.linalg.eigvalsh(partial_transpose)[0]


def main():
    survivors = tuple(site for site in range(N) if site not in LOSSES)
    group = tuple(
        pauli for pauli in map(graph_pauli, range(1 << N))
        if not any(pauli[site] for site in LOSSES)
    )
    assert len(group) == 16
    witnesses = {}
    for first, second in combinations(group, 2):
        witnesses.setdefault(anti_support(first, second), (first, second))
    assert 0b11 not in witnesses
    assert binary_rank(witnesses) == binary_rank([*witnesses, 0b11])
    state = graph_state()
    left = all_localization_branches(state, survivors,
                                     *witnesses[1 << 5 | 1], (0, 5))
    right = all_localization_branches(state, survivors,
                                      *witnesses[1 << 5 | 2], (5, 1))
    swapped = 0
    for (_, first), (_, second), bell in product(left, right, PAULI):
        amplitude = first @ bell.conj() @ second / np.sqrt(2)
        assert np.allclose(amplitude @ amplitude.conj().T, np.eye(2) / 8)
        swapped += 1
    verify_hierarchy()
    print(f"Survivor stabilizers: {len(group)}. One-copy Pauli witness: absent.")
    print(f"Verified {swapped} nonzero two-copy localization and swap branches.")
    print("Verified full-rank hierarchy instances k=2 through k=7.")
    print(f"Non-Pauli branch minimum PT eigenvalue: {verify_non_pauli_branch(state):.10f}.")


if __name__ == "__main__":
    main()
