# Circuit construction

## Bring antipodal partners together

Let $`r=(L-1)/2`$ and $`D=r+1`$. For $`0\leq t\lt r`$, apply SWAP gates along the matching

```math
(x,x+1\bmod N),\qquad x\equiv t\pmod 2.
```

A qubit starting at an even site moves one site clockwise per layer. A qubit starting at an odd site moves one site counterclockwise per layer. The ends of every original antipodal pair have opposite parity since $`L`$ is odd. After $`r`$ layers the directed separation is either $`1`$ or $`-1`$ modulo $`N`$, so the paired qubits occupy adjacent sites. Every site belongs to one such pair, giving a nearest-neighbor matching.

On each resulting pair, apply the inverse of a two-qubit unitary that sends $`|00\rangle`$ to $`\sqrt{1-p}\,|00\rangle+\sqrt p\,|11\rangle`$. Such a unitary is a rotation on the span of $`|00\rangle`$ and $`|11\rangle`$, extended by the identity on the other two basis states. This layer sends the entire battery to $`|0\rangle^{\otimes N}`$. The circuit has $`D`$ intersite layers. In the first $`r`$ it only permutes the initial qubits.

## Split the circuit into parallel stages

Divide the $`D`$ intersite layers into $`k+1=\lceil D/d\rceil`$ nonempty consecutive blocks of length at most $`d`$. Let $`V_1,\ldots,V_{k+1}`$ be their unitaries in time order and write

```math
|\psi_0\rangle=|\psi\rangle,\qquad
|\psi_j\rangle=V_j|\psi_{j-1}\rangle,\quad 1\le j\le k+1,
\qquad
|\psi_{k+1}\rangle=|0\rangle^{\otimes N}.
```

Use $`k+1`$ full ring registers indexed by $`0,\ldots,k`$, each holding one qubit per site. Register zero holds the incoming battery. Catalyst register $`j`$ starts in $`|\psi_j\rangle`$ for $`1\leq j\leq k`$. In each use, apply $`V_{j+1}`$ to register $`j`$. Perform these $`k+1`$ blocks in parallel. Their gates act on disjoint physical register qubits, so the combined horizontal depth is at most $`d`$. Register $`j`$ then holds $`|\psi_{j+1}\rangle`$.

At every site, cyclically shift register labels by $`1`$ modulo $`k+1`$. Now physical register zero holds $`|\psi_{k+1}\rangle`$ and physical register $`j`$ holds $`|\psi_j\rangle`$ for every $`1\leq j\leq k`$. The battery has discharged and all catalyst registers have returned to their joint initial state. An on-site cyclic shift takes at most two disjoint SWAP layers. The two involutions on register labels $`j\mapsto -j`$ and $`j\mapsto 1-j`$ compose to that shift. Fixed points take no gates.

## Resource counts

- **Persistent memory.** The catalyst uses $`k`$ qubits per site, giving $`Nk`$ in total.
- **Per use.** Horizontal depth is at most $`d`$, plus at most two layers of on-site SWAPs. Each use executes every gate of the original depth-$`D`$ circuit once across its registers, for $`ND/2`$ intersite two-qubit gates. The on-site cyclic shifts use $`Nk`$ SWAPs in total.
- **Edge bandwidth.** A bond can carry gates on as many as $`k+1`$ independent register pairs per intersite layer. A bond with a smaller bandwidth may require additional layers. The [bandwidth bound](robustness.md) quantifies this resource independently of storage.
- **Initial preparation.** The catalyst is prepared once. If block $`j`$ ends at original layer $`t_j`$, start its catalyst register in the computational ground state and apply the inverse suffix of the original discharge circuit, consisting of layers $`t_j+1`$ through $`D`$ in reverse order with every gate inverted. All suffix circuits can run in parallel on separate registers. For a nonempty catalyst this uses depth at most $`D-t_1`$ and $`(N/2)\sum_{j=1}^k (D-t_j)`$ intersite gates under the same parallel access assumption. Each later use returns the prepared state.

For a nonempty catalyst the preparation depth is optimal for these intermediate states when starting from a product across sites. The first catalyst register contains pairs at distance $`L-2t_1`$, with nonzero correlations because $`p>0`$. Below depth $`D-t_1=\lceil (L-2t_1)/2\rceil`$, the backward light cones of the two ends of such a pair are disjoint. A circuit from a product across sites would then leave these output qubits independent.
