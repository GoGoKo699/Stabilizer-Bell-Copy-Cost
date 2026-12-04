# Copy hierarchy and complexity

The generator-rank bound in the [copy cost theorem](copy-cost.md) is tight. Deciding whether one copy suffices is NP-complete, even on inputs that admit a two-copy protocol.

## An unbounded hierarchy

Fix $`k\ge1`$ and take $`V=\mathbb F_2^{2k}`$ with basis $`e_1,\dots,e_{2k}`$. Let

```math
H_0=\sum_{j=1}^k e_{2j-1}\wedge e_{2j}.
```

In the dual basis, assign $`q_a=q_b=e_1^*\wedge e_2^*`$ to the two target stations. For each of the following forms introduce two one-qubit helper stations with that form.

- Include the coordinate form $`e_i^*\wedge e_j^*`$ for each pair of indices in increasing order except the matched pairs $`(2\ell-1,2\ell)`$.
- For each $`j=1,\dots,k-1`$, include $`(e_{2j-1}^*+e_{2j+1}^*)\wedge(e_{2j}^*+e_{2j+2}^*)`$.

A single-qubit station with form $`f\wedge g`$ is realized by assigning binary Pauli coordinates $`(f(u),g(u))`$ to stabilizer label $`u`$ at that station. The sum of the station forms vanishes because they occur in pairs. The resulting global Pauli generators commute. Their independence follows because the single-qubit coordinate functionals span $`V^*`$, by the nonmatched coordinate forms for $`k\ge2`$ and by the target form when $`k=1`$. Independent commuting Hermitian generators exclude $`-I`$ from their generated group.

The helper constraints force all nonmatched entries of $`H`$ to be zero. The second group of helper constraints then requires equality of successive matched entries. The targets fix the first matched entry to one. Thus $`H_0`$ is the unique solution with rank $`2k`$ and the network has exact copy cost $`k`$. It uses $`2\binom{2k}{2}`$ one-qubit stations. For $`k>1`$, a one-copy Bell incident on $`a`$ would necessarily also involve $`b`$ because $`q_a=q_b`$. Such a pair would require a rank-two solution, so a one-copy Bell cannot involve either target.

## One-copy decision

Represent a candidate wedge $`s\wedge t`$ by the two-vector $`c_v=(s_v,t_v)`$ at each generator coordinate $`v`$. For linear forms $`f,g`$ on the generator coordinates, evaluating the decomposable station form $`f\wedge g`$ on $`s\wedge t`$ gives the determinant of the corresponding two combinations of the vectors $`c_v`$.

Reduce Boolean circuit satisfiability for AND, XOR, NOT and constant gates. Use fresh coordinates $`0,1`$ and set both target forms to $`e_0^*\wedge e_1^*`$. The target equation fixes $`\det(c_0,c_1)=1`$. A change of basis of the pair $`(s,t)`$ of determinant one takes $`c_0,c_1`$ to $`(1,0),(0,1)`$.

For each Boolean wire $`x_i`$, use generator coordinates $`p_i,r_i`$ and require three zero helper determinants,

```math
\det(c_0,c_{p_i})=0,\qquad
\det(c_1,c_{r_i})=0,\qquad
\det(c_{p_i}+c_{r_i},c_0+c_1)=0.
```

These force $`c_{p_i}=(x_i,0)`$ and $`c_{r_i}=(0,x_i)`$. An affine wire condition $`\sum_{i\in A}x_i=\alpha`$ is enforced by

```math
\det\left(\sum_{i\in A}c_{p_i}+\alpha c_0,c_1\right)=0.
```

This covers XOR, NOT, constants and the output requirement. For an AND gate with ordered inputs $`i,j`$ and fresh output $`k`$, impose

```math
\det(c_{p_i}+c_1,c_{r_j}+c_{p_k})
= x_i x_j+x_k=0.
```

Every helper condition is a decomposable form realizable at one qubit. Duplicate each helper station so the global commutation sum vanishes. The target forms also cancel in this sum. The anchor factors and the wire constraints span the generator dual, so these Pauli generators are independent. The construction has polynomial size in the circuit. The rank-two condition holds exactly for satisfiable circuits. A pair of generator labels is a polynomially checkable certificate, giving NP-completeness.

## Two-copy promise

Append a fresh AND gate whose inputs are the original output and the constant one, and require its output to be one. This preserves satisfiability. Choose wire values respecting the affine constraints while treating each AND output as a free bit, and assign the final fresh output one. Such values are found by forward evaluation after choosing the inputs and the unconstrained AND outputs. They define a first wedge $`H_1`$, satisfying every condition except possibly some AND constraints. Write $`E_k=x_i x_j+x_k`$ for the error at AND output $`k`$.

Construct another wedge $`H_2`$ with both anchors and all $`r_i`$ coordinates zero, and with nonzero two-vectors $`d_i`$ at the $`p_i`$ coordinates. Its contribution at AND output $`k`$ is $`\det(d_i,d_k)`$. The directed edges from each first input $`i`$ to its AND output $`k`$ form a forest. Indeed each output has at most one incoming edge, and the circuit's topological order precludes a directed cycle. Choose any nonzero vector at each root. At output $`k`$, choose $`d_k=d_i`$ if $`E_k=0`$, and a distinct nonzero $`d_k`$ if $`E_k=1`$. All the remaining conditions are unaffected by $`H_2`$.

It follows that $`H_1+H_2`$ is feasible with rank at most four. The reduction gives exact copy cost one for a satisfiable circuit and two for an unsatisfiable circuit. A two-copy protocol can be compiled in polynomial time on every reduction instance.
