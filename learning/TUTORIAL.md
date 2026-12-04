# Recover a Bell pair from two lossy graph copies

Two copies of the same six-qubit survivor state reach stations 0 through 5, one qubit per station per copy. We want the two distinct stations 0 and 1 to share an exact Bell pair. Each station may jointly act on its own qubits and share measurement outcomes. This example takes the same two flagged erasures in both copies.

## Identify the surviving stabilizers

Start with the eight-vertex graph whose pentagons have cycles `0–4–2–6–3–0` and `1–5–4–2–7–1`. The cycles share edge `2–4`. Erase vertices 6 and 7. The surviving graph contains the path `0–4–5–1` and leaves 3 at station 0 and 2 at station 4.

A graph generator has `X` at its vertex and `Z` at each neighbor. In the Pauli expansion of the graph state, taking the partial trace drops every term with a nonidentity factor on a lost vertex. For this flag, a graph-generator product has identity on both lost vertices precisely when it excludes their generators and either includes all of `K1`, `K2`, `K3` or includes none of them.

| Generator | Sources before loss | Pauli word on stations 0 through 5 |
| --- | --- | --- |
| `g1` | `K0` | `XIIZZI` |
| `g2` | `K4` | `ZIZIXZ` |
| `g3` | `K5` | `IZIIZX` |
| `g4` | `K1 K2 K3` | `ZXXXZZ` |

These are signed stabilizers with positive Pauli words. Each has eigenvalue +1 on the supplied mixed state.

## Localize two links

Two tensor-product stabilizers can specify a Bell pair when their local factors anticommute at both endpoints and commute at every helper. Each helper measures its nonidentity factors. Those outcomes give the signs in the two surviving endpoint stabilizers.

| Copy | First stabilizer | Second stabilizer | Sites where local factors anticommute |
| --- | --- | --- | --- |
| A | `g1 g3 = XZIZIX` | `g2 = ZIZIXZ` | 0 and 5 |
| B | `g3 = IZIIZX` | `g4 = ZXXXZZ` | 1 and 5 |

For example, on copy A, stations 0 and 5 each have factors `X,Z`. The first stabilizer has a `Z` factor on helpers 1 and 3. The second has a `Z` on helper 2 and an `X` on helper 4. Multiply the outcomes along each row of stabilizer factors.

Write `pA` and `qA` for the helper products for the first and second stabilizers on copy A. Write `pB` and `qB` for the corresponding products on copy B. An identity factor has outcome +1, and a measurement used by both products needs to be made only once.

| Copy | First helper product | Second helper product |
| --- | --- | --- |
| A | `Z1 × Z3` | `Z2 × X4` |
| B | `Z4` | `Z0 × X2 × X3 × Z4` |

Here `Zj` or `Xj` means the measured sign at station `j` on that table row's copy. On copy B, station 1 applies a Hadamard to exchange its `Z` and `X` axes. The resulting links have `XX` and `ZZ` eigenvalues `pA,qA` and `pB,qB`, respectively.

## Swap at station 5

Station 5 measures `XX` and `ZZ` on its two link qubits. These observables commute. Let the two outcomes be `sX` and `sZ`. Multiplying the two link stabilizers and the measured parity cancels station 5's factors. The endpoints inherit signs `pA pB sX` for `XX` and `qA qB sZ` for `ZZ`.

Station 1 applies `Z` if the `XX` sign is negative and `X` if the `ZZ` sign is negative. The final pair has eigenvalues +1 for both observables. Every possible outcome record permits the correction. The quantum operations couple qubits only within a station.

## See why one copy cannot suffice

A stabilizer pair on one copy gives one wedge of generator labels, whose alternating matrix has rank at most two. In this example the local commutation equations for the original endpoints 0 and 1 force the coefficients

```text
h12 = h23 = h34 = 1
h14 = h24 = 0
h13 is free
```

Both resulting four-by-four alternating matrices have rank four over the two-element field. The determinant is the square of `h12 h34 + h13 h24 + h14 h23`, and this expression equals 1 for either value of `h13`. The two links above exhibit one decomposition into two wedges.

The [copy theorem](../science/copy-cost.md) proves that this rank bound applies even when a stabilizer protocol uses ancillary qubits, adapts to classical outcomes, and postselects. A separate [amplitude calculation](../science/erasure-example.md) rules out every one-copy branch with a pure entangled output under arbitrary local operations with classical communication. The same graph admits a mixed entangled output with a one-copy non-Pauli measurement. The example distinguishes the resources needed for a heralded pure Bell pair and for a mixed entangled state.

Return to the [milestones](MILESTONES.md) for the full reasoning path, or run the [finite checks](../verification/README.md) on this graph.
