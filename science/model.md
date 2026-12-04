# Stabilizer network model

The network has $`N`$ separated stations, with $`n_i`$ qubits at station $`i`$ and $`n=\sum_i n_i`$. A rank-$`m`$ stabilizer group $`S`$ consists of $`2^m`$ commuting signed Hermitian Paulis and excludes $`-I`$. A copy of the input is the normalized projector onto their common $`+1`$ eigenspace,

```math
\rho_S = 2^{-n}\sum_{P\in S} P.
```

The $`m`$ independent generators are known. Each copy assigns qubits to the same stations. The task is to leave one exact Bell pair on designated output qubits at two distinct stations $`a,b`$. The remaining state can be discarded. The number of copies counts the input to the full protocol. The converse fixes a copy count $`k`$ and allows a heralded success branch of any nonzero probability.

The operation class in the general theorem is **stabilizer LOCC**. A station can carry out Clifford gates on its own qubits, including across copies, measure its local Pauli observables, append its own stabilizer ancillas and discard local systems. Stations can communicate classical outcomes and use them to choose subsequent operations. Every ancilla is supplied locally, and interstation communication is classical. The [erasure example](erasure-example.md) gives a further converse for arbitrary LOCC in that specific network.

## Heralded loss

A graph state with edge set $`E`$ is prepared using $`CZ`$ on every edge from one $`|+\rangle`$ per vertex. For each vertex $`v`$, its graph stabilizer is

```math
K_v = X_v\prod_{w\sim v} Z_w.
```

When a known set $`L`$ of qubits is lost, trace out $`L`$. In the stabilizer expansion, terms with a nonidentity factor on $`L`$ have zero partial trace. The remaining state is the normalized stabilizer projector whose group is the surviving restriction of

```math
\left\{\prod_v K_v^{u_v} : u\in\mathbb F_2^n,
 \left.\prod_v K_v^{u_v}\right|_L=I\right\}.
```

Here the restriction condition concerns the unsigned local Pauli on $`L`$. An equivalent description samples the hidden computational-basis outcomes on $`L`$ uniformly and applies their neighboring $`Z`$ byproducts to the residual graph. The loss flag identifies $`L`$. The hidden bits are traced out, and the copies in the theorem refer to the same flagged input state.

## Local commutation

Let $`V=\mathbb F_2^m`$ label stabilizer elements in a generator basis, with $`P_u`$ the operator labeled by $`u`$. Multiplication of the operators corresponds to addition of their labels. Commutation depends only on the unsigned Pauli factors. If the unsigned restriction of $`P_u`$ to station $`i`$ has binary Pauli coordinates $`(x_i(u),z_i(u))`$, define

```math
q_i(u,v)= x_i(u)\cdot z_i(v)+z_i(u)\cdot x_i(v).
```

All arithmetic is over $`\mathbb F_2`$. A value of one means the station-local factors anticommute. Write $`\Lambda^2 V`$ for the space with basis $`e_j\wedge e_\ell`$ for $`j<\ell`$. Each $`q_i`$ defines a linear map on this space by $`q_i(u\wedge v)=q_i(u,v)`$. The map $`Q`$ stacks those station bits, and the target vector $`\tau`$ is one at $`a,b`$ and zero at other stations.

An element $`H\in\Lambda^2 V`$ has an alternating matrix with entries $`H_{j\ell}=H_{\ell j}`$ equal to the coefficient of $`e_j\wedge e_\ell`$, with zero diagonal. This rank is unchanged by a change of generator basis. The matrix for $`u\wedge v`$ is $`uv^{\mathsf T}+vu^{\mathsf T}`$.

[Exact copy cost and compiler](copy-cost.md)
