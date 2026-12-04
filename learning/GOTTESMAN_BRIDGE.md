# From stabilizer codes to Bell localization

The educational anchor is Daniel Gottesman, *Stabilizer Codes and Quantum Error Correction*, Caltech PhD thesis, 1997. The arXiv PDF is version 1, dated 28 May 1997. Page ranges below use the page numbers printed in the thesis. [Thesis PDF](https://arxiv.org/pdf/quant-ph/9705052)

## Read the relevant sections

| Section | Printed pages | Connection |
| --- | --- | --- |
| `3.2, The General Stabilizer Code | 18–21 | A commuting Pauli group defines a shared eigenspace. The supplied state is the normalized projector onto that space. |
| `3.4, Alternate Languages for Stabilizers | 23–25 | Binary Pauli coordinates turn multiplication into addition and commutation into a bilinear form. Read equation (3.23) for the commutation test. |
| `5.3, Transformations of the Stabilizer | 40–44 | Operations that normalize the Pauli group conjugate one stabilizer description into another. |
| `5.4, The Effects of Measurements | 44–46 | The measurement outcome fixes the sign of a new generator. The premeasurement subgroup commuting with the measured Pauli survives the update. |

Read `3.2 and `3.4 before the [worked example](TUTORIAL.md). Return to `5.3 and `5.4 when following the [protocol and converse](../science/copy-cost.md).

## Translate the notation

Gottesman labels an encoded space by its physical qubit count and its number of encoded qubits. Here the stabilizer group has `m` independent generators on `n` physical qubits and an eigenspace of dimension `2^(n-m)`. The project charges `k` independent input copies.

Gottesman's binary dot product sums over every qubit. The project first sums over the qubits at each station separately, producing one bit for each station. The total is zero for two global stabilizers. Individual station bits can equal one.

The binary labels omit operator phases. Keep the sign of each physical Pauli product for outcome correction. The worked example uses four explicit signed generators and makes the measurement signs visible.

## From the anchor to this project

The textbook tools determine the signed stabilizer space before and after a Pauli measurement. Three additional steps give the copy theorem.

1. Record where two stabilizers anticommute, and add the records across independent copies. A sum supported only at the two terminals lets every helper measure commuting local operators.
2. Represent a pair by its alternating matrix. Decomposing a feasible matrix into as few simple wedges as possible gives the attaining copy count.
3. Lift two output Bell generators backward through any successful stabilizer branch. Station-local Pauli updates preserve their local commutation record, so a protocol using `k` copies supplies a feasible matrix of rank at most `2k`.

The loss calculation, the exact copy theorem, and the finite graph example are developed in the project's [model](../science/model.md), [copy theorem](../science/copy-cost.md), and [erasure example](../science/erasure-example.md). The last of these uses explicit amplitudes to extend the one-copy converse to arbitrary local operations on that graph.
