# Project understanding map

The 30 milestones follow the scientific argument. The first 12 connect input states, Pauli operations, and the exact Bell target. The remaining 18 move from one compatible stabilizer pair to the copy theorem, its loss example, and its complexity consequences. The [Gottesman bridge](GOTTESMAN_BRIDGE.md) supplies the stabilizer foundations. The scientific proof pages give the exact statements.

| Phase | Route | Conceptual connection |
| --- | --- | --- |
| Background and preliminaries | [M01](#m01-stations-specimens-and-copies)–[M06](#m06-normalized-stabilizer-projectors) | Physical specimens, the exact output, and stabilizer projectors |
| Background and preliminaries | [M07](#m07-graph-state-generators)–[M12](#m12-the-complete-localization-task) | Loss and measurement in the complete network model |
| Narrative and innovation | [M13](#m13-two-compatible-correlation-rows)–[M20](#m20-putting-the-copy-theorem-together) | The copy formula and its attaining local protocol |
| Narrative and innovation | [M21](#m21-the-obstruction-from-a-cut)–[M26](#m26-a-mixed-entangled-branch) | Cuts, the two-copy erasure example, and exact purity |
| Narrative and innovation | [M27](#m27-a-hierarchy-of-copy-costs)–[M30](#m30-the-scientific-result-as-a-whole) | Copy hierarchies, computational complexity, and scope |

## Background and preliminaries

### M01 Stations, specimens, and copies

**Central question.** What is supplied to a station in one run?

**Understanding target.** Track a qubit by its station and copy. A fixed copy count specifies how many specimens enter the protocol.

**Dependencies and role.** None. The station and copy indices describe which quantum systems can interact.

**Connection.** n local qubits split into stations describes the network. Independent copies provide another tensor factor for each station. [Network model](../science/model.md)

### M02 Marginals and discarding

**Central question.** How do we describe the qubits that remain after loss or readout?

**Understanding target.** Use the partial trace to remove qubits and retain the state of the systems that are still available.

**Dependencies and role.** M01. The retained subsystem can include qubits at several stations.

**Connection.** The trace of a Pauli product across erased qubits leaves a term only when its factor on every erased qubit is identity. [Heralded loss](../science/model.md#heralded-loss)

### M03 The requested Bell pair

**Central question.** What counts as exact success?

**Understanding target.** Identify the Bell state from its two correlation signs, and use a local Pauli to correct each sign.

**Dependencies and role.** M01–M02. Exact success is a statement about a designated marginal in an outcome branch.

**Connection.** A pure Bell marginal factors from any retained auxiliary system. This is the target in both the forward circuit and the converse. [Network model](../science/model.md)

### M04 Pauli words and signs

**Central question.** How can a long string of local operators encode a correlation?

**Understanding target.** Interpret a Pauli word as a tensor product, distinguish its overall sign from its unsigned factors, and determine when two factors anticommute.

**Dependencies and role.** M01–M03. A signed word can describe correlations across many stations.

**Connection.** The binary description tracks commutation while the physical signed word gives eigenvalues for outcome correction. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections)

### M05 Stabilizer groups and generator labels

**Central question.** How do a few generators specify many Pauli correlations?

**Understanding target.** Label the group elements by bit strings and form a product by selecting generators. Explain why multiplication adds the labels modulo two.

**Dependencies and role.** M04. Independent commuting generators give a unique description of each correlation.

**Connection.** The labels become the coordinates for the project's alternating matrices. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections) · [Local commutation](../science/model.md#local-commutation)

### M06 Normalized stabilizer projectors

**Central question.** What kind of mixed state does the theorem use?

**Understanding target.** Expand the normalized projector over the stabilizer group and obtain its eigenspace dimension from the independent constraints.

**Dependencies and role.** M02, M04–M05. The density matrix represents a uniform state within the shared eigenspace.

**Connection.** Erasure can leave logical degrees of freedom unfixed. Every surviving generator still fixes the reduced state. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections) · [Network model](../science/model.md)

### M07 Graph-state generators

**Central question.** Where do the stabilizer words of a graph state come from?

**Understanding target.** Start from the product plus state, conjugate by controlled-Z on graph edges, and assign the generator containing X at each vertex and Z on its neighbors.

**Dependencies and role.** M04–M06. Graph locality becomes support of generator factors.

**Connection.** This rule generates the initial tableau used for the flagged example. [Heralded loss](../science/model.md#heralded-loss)

### M08 Flags and hidden outcomes

**Central question.** What does a heralded erasure reveal?

**Understanding target.** Derive the surviving Pauli subgroup and interpret the same mixed state as an average over hidden measurement results of lost qubits.

**Dependencies and role.** M02, M06–M07. The flags give erased locations. Hidden bits give unknown neighboring Z signs.

**Connection.** The subgroup description supports the rank calculation, and the hidden-bit representation supports the general-LOCC proof for the graph. [Heralded loss](../science/model.md#heralded-loss) · [Flagged graph analysis](../science/erasure-example.md)

### M09 Station commutation bits

**Central question.** How can globally commuting stabilizers have incompatible local factors?

**Understanding target.** Compute the binary Pauli pairing separately at each station and verify that its sum over all stations is zero.

**Dependencies and role.** M04–M05. A globally commuting pair has an even number of anticommuting station restrictions.

**Connection.** The project uses the full vector of local pairing bits to track where a Bell link can terminate. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections) · [Local commutation](../science/model.md#local-commutation)

### M10 Local Clifford conjugation

**Central question.** How can two anticommuting Pauli words become X and Z on one qubit?

**Understanding target.** Follow Clifford conjugation within a single station and infer how the symplectic pairing permits reduction to one designated qubit.

**Dependencies and role.** M03–M04, M09. Local gates can regroup Pauli support within one laboratory.

**Connection.** This reduction turns the endpoint factors of two long stabilizers into the requested Bell axes. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections) · [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol)

### M11 Conditioning on a Pauli measurement

**Central question.** What stabilizers survive a measurement outcome?

**Understanding target.** Identify the old commuting subgroup and the signed outcome operator. Track how discarding or appending a local stabilizer ancilla affects the description.

**Dependencies and role.** M02, M04–M06, M10. Branch evolution supplies the basic moves of a stabilizer protocol.

**Connection.** Measurement updates will also allow us to follow two Bell generators backward through a successful transcript. [Gottesman bridge](GOTTESMAN_BRIDGE.md#read-the-relevant-sections) · [Successful branches](../science/copy-cost.md#lifting-a-success-branch)

### M12 The complete localization task

**Central question.** Which resources and success events does the theorem quantify?

**Understanding target.** State the supplied stabilizer projector, the station partition, the copy budget, the allowed local operations, and the exact Bell target.

**Dependencies and role.** M01–M11. This assembles the physical, algebraic, and statistical parts of the model.

**Connection.** The copy cost includes all supplied copies and covers any positive-probability exact success branch in the stabilizer model. [Network model](../science/model.md)

## Narrative and innovation

### M13 Two compatible correlation rows

**Central question.** How can two stabilizers produce a Bell pair by local measurements?

**Understanding target.** Find the helpers where the rows commute and the two endpoints where they anticommute. Derive the resulting endpoint signs.

**Dependencies and role.** M03, M09–M12. This is the one-copy construction used on each of the two links.

**Connection.** A helper's measurable Pauli factors and the endpoint's Clifford reduction have distinct roles in the same branch. [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol) · [Worked example](TUTORIAL.md)

### M14 Adding local bits across copies

**Central question.** What changes when a station holds more than one copy?

**Understanding target.** Add the commutation bits from copies modulo two and exhibit local compatibility even when a pair of factors in an individual copy anticommutes.

**Dependencies and role.** M09, M12–M13. A local laboratory can operate jointly on its own copy registers.

**Connection.** Cross-copy cancellation can leave exactly two terminal bits after some helper bits cancel. [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol)

### M15 Wedges and alternating matrices

**Central question.** How is a pair of stabilizer labels represented by a matrix?

**Understanding target.** Form the alternating matrix of a pair and check how it encodes their station commutation bits under a linear map.

**Dependencies and role.** M05, M09, M14. A simple wedge represents the contribution of one copy.

**Connection.** The total matrix adds contributions from several copies. Its coordinate description makes the compatibility constraints linear. [Local commutation](../science/model.md#local-commutation) · [Copy theorem](../science/copy-cost.md)

### M16 Solving the target equations

**Central question.** How do we calculate whether the required commutation vector is attainable?

**Understanding target.** Build the station-by-wedge matrix and solve its linear equations for two terminal bits and zero helper bits.

**Dependencies and role.** M13–M15. The linear solve constructs a feasible algebraic witness.

**Connection.** An inconsistent system yields a cut certificate. A consistent system gives a circuit after decomposition. [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol) · [Separating cuts](../science/copy-cost.md#separating-cuts)

### M17 Reading rank as a copy count

**Central question.** Why does one simple wedge account for at most two ranks?

**Understanding target.** Follow alternating elimination and count how many simple wedges a rank-two-times-k matrix needs.

**Dependencies and role.** M05, M15–M16. Pivot elimination turns the rank into a minimal wedge length for that matrix.

**Connection.** The best rank among feasible matrices is the relevant candidate for minimum copy cost. [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol)

### M18 The operational compiler

**Central question.** How does a feasible matrix tell each station what to do?

**Understanding target.** Decompose the matrix, select two stabilizers per copy, measure the commuting helper factors, and derive the output Pauli correction.

**Dependencies and role.** M10, M13–M17. This converts a classical solution into a station-local quantum circuit.

**Connection.** The circuit succeeds on every nonzero branch. Gaussian elimination finds a feasible witness, and the selected witness rank charges its copy use. [Protocol and compilation](../science/copy-cost.md#constructing-the-protocol)

### M19 Lifting a successful branch

**Central question.** Why does adaptivity preserve the commutation evidence needed for the converse?

**Understanding target.** Start with the two output Bell generators and follow preimages through local Cliffords, local ancillas, discards, and Pauli outcomes.

**Dependencies and role.** M03, M09–M11, M14. Each operation preserves the local commutation vector of the lifted pair.

**Connection.** On any successful branch the lifted pair gives a feasible matrix with rank at most twice the supplied copies. [Successful branches](../science/copy-cost.md#lifting-a-success-branch)

### M20 Putting the copy theorem together

**Central question.** Why do the construction and the converse yield the same optimum?

**Understanding target.** Relate the minimum feasible matrix rank to deterministic readout, and apply the branch lift to any protocol with a smaller copy budget.

**Dependencies and role.** M17–M19. This joins one positive construction and one resource converse.

**Connection.** An ability to postselect allows a branchwise success criterion. The lower bound already covers that criterion. [Copy theorem](../science/copy-cost.md)

### M21 The obstruction from a cut

**Central question.** What does an inconsistent target equation mean for the actual state?

**Understanding target.** Use a dual certificate to identify a terminal-separating cut and show why commuting restrictions make the state separable across it.

**Dependencies and role.** M06, M09, M16, M20. A row dependency becomes a physical obstruction to distributing a Bell pair.

**Connection.** The cut condition decides finite feasibility. The matrix rank gives a finer copy cost when the cut obstruction is absent. [Separating cuts](../science/copy-cost.md#separating-cuts)

### M22 The two-pentagon survivor tableau

**Central question.** What correlations survive the two erasures in the worked graph?

**Understanding target.** Recover the four survivor generators and predict the hidden Z byproducts from the unknown loss outcomes.

**Dependencies and role.** M07–M08, M12. The graph has a small explicit stabilizer subgroup with two independent hidden bits.

**Connection.** The tableau and residual graph describe the same state in the two languages needed by the example. [Flagged graph analysis](../science/erasure-example.md) · [Worked example](TUTORIAL.md)

### M23 The graph's rank-four certificate

**Central question.** Why do all feasible matrices for stations 0 and 1 have rank four?

**Understanding target.** Translate the six station constraints to a small alternating matrix and evaluate its determinant for both feasible choices.

**Dependencies and role.** M15–M17, M20, M22. This yields the stabilizer cost for a concrete fixed loss flag.

**Connection.** The rank obstruction remains even though the target commutation vector belongs to the image of the linear system. [Flagged graph analysis](../science/erasure-example.md)

### M24 Two link measurements and a swap

**Central question.** Which local measurements attain the copy budget on the graph?

**Understanding target.** Track the Pauli words for the two links, the signs read at the helpers, and the outcomes of the Bell measurement at station 5.

**Dependencies and role.** M03, M13, M18, M22–M23. This follows an attaining protocol through its final corrections.

**Connection.** The only cross-copy quantum interaction is local at the station joining the links. Classical signs specify the terminal Bell pair. [Worked example](TUTORIAL.md)

### M25 Exact purity under arbitrary local operations

**Central question.** How does the example rule out one-copy exact success with general local filters?

**Understanding target.** Refine a successful branch to product Kraus factors and use output purity to test proportionality of the four hidden-bit amplitude matrices.

**Dependencies and role.** M02–M03, M08, M22–M24. This is an additional graph-specific argument using amplitudes.

**Connection.** A full-rank output requires invertible endpoint filters. The loss-induced Z dependence obstructs a common pure output. [Flagged graph analysis](../science/erasure-example.md)

### M26 A mixed entangled branch

**Central question.** What can a non-Pauli measurement reveal from a single copy of the graph?

**Understanding target.** Use the negative partial transpose of an explicit conditional state to certify mixed entanglement.

**Dependencies and role.** M02–M03, M22, M25. This separates two operational goals on the same source.

**Connection.** The exact output contract is essential when interpreting both the two-copy threshold and the mixed entangled branch. [Flagged graph analysis](../science/erasure-example.md)

### M27 A hierarchy of copy costs

**Central question.** Can the best copy count grow with the number of generators?

**Understanding target.** Follow the duplicated local constraints that pick out a prescribed full-rank matrix and certify the copy count for every member of the family.

**Dependencies and role.** M15–M20. The family shows how local compatibility can force many independent wedges.

**Connection.** The construction attains the general rank bound and rules out a simple chain of one-copy links from either terminal. [Hierarchy and complexity](../science/hierarchy-and-complexity.md)

### M28 One-copy decision complexity

**Central question.** Why can determining the smallest cost be harder than finding a workable protocol?

**Understanding target.** Read the Boolean determinant encoding, the rank-two certificate, and the rank-four witness under the one-or-two-copy promise.

**Dependencies and role.** M15–M17, M20, M27. The promise gives a practical circuit while the decision about one copy remains hard in the worst case.

**Connection.** This explains the distinct guarantees of polynomial feasible compilation and copy-optimal compilation. [Hierarchy and complexity](../science/hierarchy-and-complexity.md)

### M29 Reproducible evidence and theorem scope

**Central question.** Which conclusions are established by proof, and which calculations are checked on finite instances?

**Understanding target.** Match the exact theorems to their assumptions and identify the graph, rank, or conditional-state checks that corroborate their concrete examples.

**Dependencies and role.** M20–M28. Evidence can be interpreted at the same scope as the claim.

**Connection.** The general minimum-copy formula is for stabilizer operations. The eight-vertex example also has an arbitrary-LOCC exact threshold. [Copy theorem](../science/copy-cost.md) · [Flagged graph analysis](../science/erasure-example.md) · [Finite checks](../verification/README.md)

### M30 The scientific result as a whole

**Central question.** What can a separated stabilizer network recover from identical imperfect copies?

**Understanding target.** Explain finite feasibility through cuts, the exact stabilizer copy count through alternating rank, and the circuit through local Pauli readout.

**Dependencies and role.** M20–M29. This joins feasibility, resources, construction, and the exact-output condition.

**Connection.** The worked graph shows how a lost specimen can remain useful across repetitions, and the hierarchy and decision gap establish the scope of that possibility. [Copy theorem](../science/copy-cost.md) · [Flagged graph analysis](../science/erasure-example.md) · [Hierarchy and complexity](../science/hierarchy-and-complexity.md)
