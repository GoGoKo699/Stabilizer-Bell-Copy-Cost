# Two pentagons with two heralded losses

Take the graph on vertices $`0,\dots,7`$ with two pentagons sharing their $`2`$–$`4`$ edge.

```text
(0,3) (0,4) (1,5) (1,7) (2,4) (2,6) (2,7) (3,6) (4,5)
```

The graph state loses vertices $`6,7`$. Each surviving qubit is at its own station. The targets are $`0,1`$. The following three conclusions apply to this fixed flagged input.

- Two copies suffice for a deterministic exact Bell pair by stabilizer LOCC.
- One copy cannot produce any pure entangled state of the two target qubits, even with postselection and arbitrary LOCC.
- One copy can produce a mixed entangled target state with non-Pauli local measurements. Every one-copy stabilizer LOCC target state is separable.

## Stabilizers and two-copy protocol

In a product of graph generators, cancellation at the lost sites requires $`u_2+u_3=0`$ and $`u_1+u_2=0`$. Thus a basis of the survivor group is $`g_1=K_0`$, $`g_2=K_4`$, $`g_3=K_5`$ and $`g_4=K_1K_2K_3`$, restricted to surviving sites. The six-qubit Pauli strings in vertex order are

```text
XIIZZI
ZIZIXZ
IZIIZX
ZXXXZZ
```

Write $`e_{j\ell}^{\ast}=e_j^{\ast}\wedge e_\ell^{\ast}`$ in the dual generator basis. The site forms in vertex order are

```math
e_{12}^{\ast}+e_{14}^{\ast},\quad
e_{34}^{\ast},\quad
e_{24}^{\ast},\quad
e_{14}^{\ast},\quad
e_{12}^{\ast}+e_{23}^{\ast}+e_{24}^{\ast},\quad
e_{23}^{\ast}+e_{34}^{\ast}.
```

The target equations give $`h_{12}=h_{23}=h_{34}=1`$, $`h_{14}=h_{24}=0`$, and leave $`h_{13}`$ free. Both feasible matrices have Pfaffian

```math
h_{12}h_{34}+h_{13}h_{24}+h_{14}h_{23}=1,
```

so both have rank four. For a direct protocol choose $`H=(e_1+e_3)\wedge e_2+e_3\wedge e_4`$. The first wedge produces a Bell pair between $`0`$ and $`5`$ and the second between $`1`$ and $`5`$. Station $`5`$ performs a local Bell measurement to swap the entanglement onto $`0,1`$.

## Exact one-copy converse for arbitrary local operations

Let $`x,y`$ be the hidden computational-basis bits of lost vertices $`6,7`$. The surviving graph has path $`0`$–$`4`$–$`5`$–$`1`$ and leaf edges $`0`$–$`3`$ and $`4`$–$`2`$. The hidden bits apply $`Z^x`$ at vertex $`3`$, $`Z^{x+y}`$ at vertex $`2`$, and $`Z^y`$ at target $`1`$. They are uniform and unobserved.

Suppose a successful arbitrary LOCC branch yields a pure entangled target state. The success map, including discarding at helpers, has a separable Kraus decomposition. We can inspect a nonzero product Kraus term because purity of the target state forces each such term to have output supported on that same pure state. Each helper Kraus factor is a bra on a single input qubit. Each endpoint factor maps one qubit to one qubit and must be invertible for this term to have entanglement. Thus, before the endpoint factors, every nonzero target amplitude matrix in this term must be proportional to one full-rank matrix.

For the two helper leaves set $`f_j(t)=\langle m_j|Z^t|+\rangle`$ and $`D_{j,u}=\mathrm{diag}(f_j(u),f_j(u+1))`$ for $`j=2,3`$, with indices modulo two. Let $`W_4`$ and $`W_5`$ be the diagonal matrices of computational-basis coefficients of the two remaining helper bras. Using the Hadamard matrix $`F`$ to express each path edge, the target amplitude matrix is, up to common normalization,

```math
M_{xy}=D_{3,x}F W_4 D_{2,x+y}F W_5F Z^y.
```

Each input component has the same product Kraus factor from the chosen term. If one $`M_{xy}`$ has full rank, every diagonal factor in the displayed product has nonzero entries. Swapping entries gives the diagonal factors for the other hidden labels, so all four matrices then have full rank.

Proportionality of $`M_{10}`$ and $`M_{00}`$, after canceling $`F W_5F`$ on the right, requires

```math
\frac{f_3(a+1)}{f_3(a)}\cdot\frac{f_2(c+1)}{f_2(c)}
```

to be constant in the two independent indices $`a,c`$. This uses that every Hadamard entry is nonzero. Each ratio is therefore constant in its own index, and $`D_{3,1}=\pm D_{3,0}`$. Consequently $`M_{11}=\pm M_{00}Z`$, which cannot be proportional to the invertible $`M_{00}`$. The mixture over hidden outcomes thus cannot have a pure entangled output in any nonzero success branch. The argument covers product Kraus branches of separable operations, which include LOCC.

## Mixed entanglement from non-Pauli readout

For helper $`j`$, apply the binary measurement with effects $`E_j=(I+r_j\cdot\sigma)/2`$ and $`I-E_j`$. In $`(X,Y,Z)`$ coordinates choose

```math
\begin{aligned}
r_2&=(-4,-4,-4)/7,&
r_3&=(-11,11,-3)/16,\\
r_4&=(11,11,3)/16,&
r_5&=(3,-11,-11)/16.
\end{aligned}
```

Their squared norms are $`48/49`$ for $`r_2`$ and $`251/256`$ for the other three vectors, so the effects are valid. The helper marginal is maximally mixed. The helper-only subgroup is trivial because any generator product acting trivially at both targets has all four basis coefficients zero. Therefore the event with outcome $`E_j`$ at all four helpers occurs with probability $`1/16`$.

Take the partial transpose of the normalized conditional target state at vertex $`1`$. Its Pauli expansion gives the following exact matrix, with the common factor $`1/28672`$.

```text
[ 11292          1573-1573i   -504          -1573-1573i ]
[ 1573+1573i     6916         -2299-2299i    726i        ]
[ -504          -2299+2299i    3548          2299+2299i ]
[ -1573+1573i   -726i          2299-2299i    6916        ]
```

Its determinant is $`-766691953033/5279854836580352`$. The matrix is Hermitian and has a negative eigenvalue, which certifies entanglement in this branch.

In any one-copy stabilizer LOCC branch, the target reduced state is a normalized two-station stabilizer projector. If it were entangled, its stabilizer group would contain a pair anticommuting at both stations by the [cut criterion](copy-cost.md#separating-cuts). Local Cliffords would then produce an exact Bell pair, contrary to the one-copy rank bound. Mixing such branches preserves separability.
