# Exact frontier and partial-work bound

## Full extraction

For a cap of $`d\geq1`$ intersite layers in the [battery model](model.md), define

```math
D=\frac{L+1}{2},\qquad
k=\left\lfloor\frac{L-1}{2d}\right\rfloor
  =\left\lceil\frac{D}{d}\right\rceil-1.
```

Any protocol that extracts all $`Np\Delta`$ of the work and returns its catalyst exactly satisfies

```math
\dim C\ \ge\ 2^{Nk}\operatorname{rank}(\sigma_C).
```

With $`m`$ catalyst qubits at every site this forces $`m\geq k`$. A pure catalyst attains equality with at most two extra layers of on-site SWAPs. Equivalently, the smallest horizontal depth at uniform budget $`m`$ is

```math
d_{\min}(m)=\left\lceil\frac{L+1}{2(m+1)}\right\rceil.
```

The [construction](circuit.md) gives the upper bound. The converse follows by repeating the protocol within a light cone that cannot contain both ends of an antipodal pair.

### Repeated-use comparison

Let $`U`$ be the circuit for a single battery. Apply the same circuit sequentially to $`k`$ independent batteries, with the same physical catalyst registers in every application. This defines a joint unitary on all the battery registers and $`C`$. Idle battery registers are acted on by the identity. The composed horizontal depth is at most $`kd`$.

For the actual input, the reduced catalyst before every application is $`\sigma_C`$, and the next battery is independent of the entire system used so far. Each use therefore has the same output battery marginal and returns $`\sigma_C`$. Subsequent uses cannot change the reduced state of an earlier output battery. This works also when a use creates battery–catalyst correlations.

Now run the same joint unitary with each input battery replaced by $`\tau^{\otimes N}`$, retaining the initial $`\sigma_C`$. For any one output battery site or output catalyst site register, its backward light cone is bounded by a ball of radius $`kd`$. The ball contains at most one end of each antipodal pair because $`2kd\lt L`$. Each actual battery and its substituted copy have identical reductions there. The actual batteries are mutually independent and independent of the initial catalyst, so the entire input reductions on the cone agree. The one-site output reductions therefore agree as well, even if the catalyst stretches across the whole ring.

### Rank bound

For full work, every output battery qubit in the comparison run has reduced state $`|0\rangle\!\langle0|`$. A qubit with a pure marginal factors from the rest. All $`Nk`$ output battery qubits therefore factor in their ground state, and their joint state contributes a rank of one. The comparison input has rank $`2^{Nk}\operatorname{rank}(\sigma_C)`$. The joint circuit preserves rank, so that entire rank must fit in the output catalyst. This proves the stated bound. For $`k=0`$ the inequality reduces to $`\dim C\geq\operatorname{rank}(\sigma_C)`$, and the direct circuit achieves full work with no catalyst.

The comparison also preserves the marginal of every catalyst site. A joint state is supported on the tensor product of the supports of its marginals, so the rank bound strengthens to

```math
2^{Nk}\operatorname{rank}(\sigma_C)\ \leq\ \prod_x \operatorname{rank}(\sigma_{C_x})\ \leq\ \dim C.
```

At zero horizontal depth one can repeat the comparison arbitrarily many times. The partial-work bound proved below then rules out positive extraction for any finite catalyst.

## Partial extraction

For $`0\leq W\leq Np\Delta`$ define the mean residual occupation $`q=p-W/(N\Delta)`$. Let $`h_2`$ be the binary entropy in bits and let

```math
I_{\mathrm{sites}}(\sigma_C)=\sum_x S(\sigma_{C_x})-S(\sigma_C).
```

With exact return,

```math
kN\big[h_2(p)-h_2(q)\big]\ \le\ I_{\mathrm{sites}}(\sigma_C)
\ \le\ \sum_x\log_2\dim C_x.
```

In the comparison run, the joint input entropy is $`kN h_2(p)+S(\sigma_C)`$. Conservation of this entropy and subadditivity at the output give an upper bound by the sum of the individual battery qubit entropies and the catalyst site entropies. The latter equal $`S(\sigma_{C_x})`$ term by term by the light-cone comparison and exact actual return. A qubit with excitation probability $`a`$ has entropy at most $`h_2(a)`$, since dephasing in the energy basis preserves its populations and cannot decrease its entropy. Every one of the $`k`$ battery outputs has mean occupation $`q`$ across its sites. Concavity of $`h_2`$ bounds the sum of all battery qubit entropies by $`kN h_2(q)`$. Combining the inequalities proves the claim.

If $`k\geq1`$ and the initial catalyst factors across sites, then $`I_{\rm sites}=0`$ and positive work is impossible. At full work, $`q=0`$ and the entropy proof gives a correlation requirement of $`kN h_2(p)`$ bits, while the rank proof gives the exact finite memory threshold. These two statements concern different properties of the supplied catalyst.
