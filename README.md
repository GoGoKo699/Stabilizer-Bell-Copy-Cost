# Stabilizer Bell Copy Cost

**How many copies of a distributed stabilizer state are needed to recover one exact Bell pair?** The answer is an alternating matrix rank. The input is a known mixed stabilizer state shared among separate stations. Each station may process its own qubits jointly across copies using Clifford gates and Pauli measurements. The stations communicate classically.

For two specified terminals, find an alternating matrix whose local commutation bits are one at the terminals and zero at every helper. The minimum number of independent copies is

```math
k_{\min}=\frac12\min_{H:\,Q(H)=e_a+e_b}\mathrm{rank}_{\mathbb F_2}(H).
```

Every feasible instance has a deterministic protocol. A branchwise converse covers adaptive stabilizer operations and postselection. The linear system is feasible exactly when no separable cut separates the terminals. A separable cut also rules out exact Bell localization under arbitrary local operations and classical communication with any number of copies.

| Setting | Result |
|---|---|
| Known mixed stabilizer state | Linear elimination decides finite feasibility and compiles a protocol. Minimum copy count can be NP-hard even with a one-or-two-copy promise. |
| Two pentagons sharing one edge, with two flagged losses | **Two copies are necessary and sufficient** for the chosen terminals, even under arbitrary local operations and postselection. |
| Growing families of one-qubit stations | The minimum stabilizer copy count grows without bound and can attain half the number of independent generators. |

In the two-pentagon example, the first copy supplies a Bell link from the first terminal to an intermediate station. The second copy supplies a link to the other terminal. A local Bell measurement joins the links. Non-Pauli helper measurements can already produce a mixed entangled pair from one copy. The two-copy threshold concerns an exact pure Bell output.

## Read the science

| Question | Account |
|---|---|
| What is supplied after loss, and what counts as one copy? | [Network model](science/model.md) |
| What do the rank formula and compiler guarantee? | [Copy theorem and circuit](science/copy-cost.md) |
| Why does one copy fail on the eight-vertex graph? | [Heralded-loss example](science/erasure-example.md) |
| How large and how hard can the copy cost be? | [Hierarchy and complexity](science/hierarchy-and-complexity.md) |
| Where do the stabilizer machinery and loss model come from? | [Related work](references/RELATED_WORK.md) |
| Which examples can I reproduce? | [Verification](verification/README.md) |

The unrestricted one-copy converse concerns the stated graph and fixed loss pattern. The general minimum-rank formula and computational hardness concern stabilizer operations. Copy counts are for the already supplied mixed inputs. The probability of obtaining their loss flags is a separate preparation cost.

## Learn and reproduce

The educational anchor is **Daniel Gottesman, *Stabilizer Codes and Quantum Error Correction* (1997)**. The [source bridge](learning/GOTTESMAN_BRIDGE.md) connects the stabilizer formalism and Pauli measurement update to the reverse-lifting argument. The [worked tutorial](learning/TUTORIAL.md) follows the two-pentagon circuit, and the [30 milestones](learning/MILESTONES.md) give a route from stabilizer projectors to the copy hierarchy.

Run the exact copy compiler on the graph example from the repository root.

```sh
python3 verification/compile_copy_cost.py --exact
```

The compiler selects a binary witness and returns the corresponding generator labels on each copy. [Verification](verification/README.md) gives the input format, additional finite checks, and their scope. The [reading guide](llms.txt) maps specific questions to the authoritative accounts.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
