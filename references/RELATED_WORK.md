# Related work

The main theorem concerns one prescribed Bell pair from identical copies of a known mixed stabilizer state. Each station can act jointly on its own qubits and retains its spatial identity throughout the protocol.

## Local commutation and stabilizer extraction

Makuta, Kuzaka and Augusiak construct the station-local commutation vectors and their span in §3, Eq. (28) and Lemma 1. Their fixed-cut result supplies the connection between restricted stabilizer commutation and separability. The present copy theorem adds a decomposition into localizable Pauli pairs across copies, the optimal rank cost, and a branchwise converse. [Fully non-positive-partial-transpose genuinely entangled subspaces](https://arxiv.org/abs/2203.16902)

Bravyi, Fattal and Gottesman use local symplectic products in the classification of pure stabilizer states and their GHZ tensor factors. Englbrecht, Kraft and Kraus develop party-local Clifford classifications via tuples of alternating forms. These results give structural context for the same symplectic data. The copy theorem uses auxiliary stations, measurements and known mixed projectors. [GHZ extraction yield](https://arxiv.org/abs/quant-ph/0504208) · [Transformations of stabilizer states in quantum networks](https://arxiv.org/abs/2203.04202)

Gu, Oliviero and Leone give an exact extraction normal form across a chosen bipartition when all qubits within each side can undergo joint operations. The cut argument here uses that same mechanism. The two-pentagon example keeps each helper separate, which makes two copies necessary despite entanglement across every cut separating the terminals. [Magic-induced computational separation in entanglement theory](https://arxiv.org/abs/2403.19610)

## Loss, locality and activation

Morley-Short, Gimeno-Segovia, Rudolph and Cable identify loss-tolerant paths using compatible logical Pauli representatives on a single stabilizer state. Bell, Pettersson and Paesani use graph-code measurement strategies to exploit heralded loss. These works establish the single-copy Pauli measurement mechanism used by the construction. The copy theorem permits each station to couple its registers from repeated copies, so a commutation bit can cancel locally across copies before measurement. [Stabilizer pathfinding](https://arxiv.org/abs/1807.08729) · [Optimizing graph codes for measurement-based loss tolerance](https://doi.org/10.1103/PRXQuantum.4.020328)

Wang and Ying use stabilizers to construct unlockable bound entanglement. Shor, Smolin and Thapliyal show that overlapping placements of Smolin resources can cancel hidden Pauli information and permit distillation. These are antecedents for using correlated Pauli constraints. The current theorem fixes the station assignment, repeats the same state, and determines the exact stabilizer copy cost for one specified pair. [Multipartite unlockable bound entanglement](https://doi.org/10.1103/PhysRevA.75.052332) · [Superactivation of bound entanglement](https://arxiv.org/abs/quant-ph/0005117)

## Complexity and nearby recovery problems

Dahlberg, Helsen and Wehner establish NP-completeness for converting a pure graph resource into multiple prescribed Bell pairs with single-qubit Clifford and Pauli operations. The hardness statement here fixes one prescribed pair from a mixed projector and promises a deterministic two-copy protocol. [Transforming graph states to Bell-pairs is NP-complete](https://doi.org/10.22331/q-2020-10-22-348)

The Quantum Erasure Recovery Compiler uses the same local anticommutation bit and branchwise lift for logical recovery after known losses. It counts intersite CNOTs using a weighted T-join and keeps a reference untouched. Here the supplied systems are identical mixed copies, the stations couple only their own registers, and alternating rank counts copies. The Calibration-Free Entanglement Wire proves an exact yield for a single pure Ising chain with unknown angles and a fixed angle-independent protocol. That access model supplies a different source of uncertainty and a different use of postselection. [Quantum Erasure Recovery Compiler](https://github.com/GoGoKo699/Quantum-Erasure-Recovery-Compiler/blob/f3085ffc6ace676b8bdbec51e4cacfa81ced061d/science/theorem.md) · [Calibration-Free Entanglement Wire](https://github.com/GoGoKo699/Calibration-Free-Entanglement-Wire/blob/7266f5609486178101801bc521d2b44d60993d5b/science/exact-local-yield.md)

The [bibliography](references.bib) gives the primary-source identifiers. The [learning bridge](../learning/GOTTESMAN_BRIDGE.md) uses Gottesman’s thesis for the stabilizer state and measurement formalism.
