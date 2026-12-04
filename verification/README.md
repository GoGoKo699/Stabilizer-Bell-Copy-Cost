# Reproduce the results

Run these commands from the repository root with Python 3.10 or later.

```sh
python3 verification/compile_copy_cost.py --exact
python3 verification/check_reductions.py
```

The first command certifies a minimum of two copies for the flagged two-pentagon state and emits a pair of generator labels for each copy. The second checks 132 Boolean circuits, 160 conditioned graph amplitude matrices, and the exact rational partial-transpose determinant of the non-Pauli outcome. Both commands use the standard library.

## Compile a supplied tableau

The input consists of comma-delimited independent, mutually commuting Pauli words on the same qubits. Each word lists one factor from `I`, `X`, `Y`, and `Z` at each qubit. The compiler uses unsigned words because the feasibility and cost depend on the binary commutation forms. Use the actual signed stabilizers when interpreting the measurement bits and applying the corrections in the [protocol](../science/copy-cost.md#constructing-the-protocol).

```sh
python3 verification/compile_copy_cost.py --generators XX,ZZ --targets 0 1 --exact
python3 verification/compile_copy_cost.py --generators XXXX,ZZZZ --stations 0,1,1,2 --targets 0 2
```

Targets and generating word labels use zero-based indices. By default each qubit is its own station. The station list assigns each qubit to a station and may put several qubits at one site. With no `--exact` flag, the solver uses binary elimination and returns a feasible copy budget. The flag enumerates the affine solution space and can take exponential time in its nullity. The emitted labels are classical instructions for the local Pauli readout and Clifford gates.

## Direct state-vector checks

```sh
python3 verification/check_states.py
```

This optional check uses NumPy. It constructs the pre-erasure graph amplitudes explicitly, retains lost qubits as purifiers during the measurement, and checks all 1024 nonzero final localization and swap branches. It independently checks representative hierarchy instances up to seven copies and reproduces the negative partial-transpose eigenvalue.

Finite checks reproduce the examples and validate the algebraic encodings. The written [copy theorem](../science/copy-cost.md), [graph converse](../science/erasure-example.md#exact-one-copy-converse-for-arbitrary-local-operations), and [complexity reduction](../science/hierarchy-and-complexity.md) supply the general claims.
