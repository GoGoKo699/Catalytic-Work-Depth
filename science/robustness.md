# Bandwidth, preparation and imperfect return

The [full-discharge frontier](frontier.md) uses a uniform memory budget and allows parallel two-qubit gates across a bond. This page quantifies three additional costs in the [same battery model](model.md). All logarithms are base two. Write $`N=2L`$, $`D=(L+1)/2`$, and $`h_2`$ for binary entropy.

## Gate count and physical bond bandwidth

Take $`L\ge3`$ odd. Divide the ring into contiguous halves $`A`$ and $`B`$. Each of the $`L`$ battery pairs crosses this cut. The density operator of an entangled pure pair has operator Schmidt rank four across its two ends, so the battery's rank across the cut is $`4^L=2^N`$. Here operator Schmidt rank is the ordinary matrix rank when coefficients are reshaped into a matrix with left and right operator bases.

Let $`R`$ be the operator Schmidt rank of the catalyst density operator across the same cut. The joint state initially has rank $`2^N R`$ by multiplicativity under tensor products. Full discharge leaves the battery pure and the catalyst returned, so the final rank is $`R`$. Each unitary within one side preserves operator Schmidt rank. A two-qubit unitary across the cut admits a sum of at most four product operators. Conjugating by it therefore multiplies operator Schmidt rank by at most sixteen. Applying this estimate to the inverse circuit gives a lower bound of $`\lceil N/4\rceil=D`$ crossing gates on each half cut.

There are $`L`$ distinct half cuts, with each bond belonging to exactly one pair of opposite boundary bonds. Summing proves the minimum intersite two-qubit gate count is $`LD`$. The native alternating matchings attain it, and the [pipelined circuit](circuit.md) uses the same gates. For the two-site ring, the single pair uses one gate and counts one intersite bond.

Now allow at most $`b\ge1`$ two-qubit gates on any physical bond in one intersite layer. The two boundary bonds of a half cut have at most $`2bd`$ crossings. Combining this bound with the exact memory frontier gives

```math
d \ge \left\lceil \frac{D}{\min\{m+1,\,2b\}}\right\rceil .
```

The smallest odd integer at or above this lower bound is sufficient. Slice the native schedule into consecutive blocks of that odd length, with a possibly shorter last block. When the blocks run in parallel, their initial matching parities alternate. At any step each parity therefore has at most $`b`$ stages, and there are at most $`m+1`$ stages in total. Relabel the registers with the same on-site cycle. This proves a gap of at most one intersite layer for the joint depth, memory and bond-capacity bounds. If $`m+1\le b`$, the original pipeline works at the lower bound for either parity.

The cut also gives a simpler bound for partial work. For mean work $`W\in[0,Np\Delta]`$ and residual mean occupation $`q=p-W/(N\Delta)`$, the initial mutual information across the cut is $`I(C_A:C_B)+Nh_2(p)`$. After the run, the joint entropy is still $`S(C)`$, and the catalyst marginal is returned. Subadditivity and concavity therefore bound the final mutual information by $`I(C_A:C_B)+Nh_2(q)`$. One intersite two-qubit gate across the cut can change mutual information by at most four bits. To see this, remove the one participating qubit from each side and bound the difference in each side's entropy by two bits using the upper and lower entropy bounds for adding back a qubit. Thus

```math
8bd \ge N\left[h_2(p)-h_2(q)\right].
```

At fixed positive work fraction and fixed $`p`$, fixed bond bandwidth forces depth to grow with the ring even with arbitrarily large catalyst capacity.

## One-time preparation

Suppose a nearest-neighbor unitary $`P`$ of intersite depth $`c`$ prepares the catalyst from a state $`\tau_C=\bigotimes_x\tau_x`$ that is product across sites. The preparation may start from a mixed product state. If a run of intersite depth $`d`$ returns the catalyst marginal exactly, then

```math
W>0 \quad\Longrightarrow\quad c+d\ge D .
```

To prove this, start after catalyst preparation, with a prepared catalyst independent of the battery. Run the discharge circuit and apply $`P^\dagger`$ to the catalyst alone. In the actual run the final catalyst marginal is $`\tau_C`$. Suppose $`c+d\lt D`$. The backward cone of each final catalyst site then contains at most one end of each battery pair. Each final battery site's backward cone also has this property, since undoing the preparation on the catalyst alone leaves the battery observables untouched. Replacing the initial battery with product Gibbs qubits therefore leaves both the final single-site battery energies and the final single-site catalyst marginals identical. Unitary invariance gives initial comparison entropy $`Nh_2(p)+\sum_xS(\tau_x)`$. Subadditivity and concavity give final entropy at most $`Nh_2(q)+\sum_xS(\tau_x)`$. Positive work has $`q\lt p\leq1/2`$, which makes these bounds incompatible.

For a run at depth $`d\le D`$, set the first stage length to $`d`$. The supplied catalyst prepares at depth $`D-d`$ by reversing the unfinished suffix of the native circuit independently on each intermediate rail, with all rails prepared in parallel. This saturates the preparation bound while saturating the memory bound.

At uniform memory budget $`m`$, let $`d_*=\lceil D/(m+1)\rceil`$. If a catalyst is prepared once from a product across sites and retained after $`r\ge1`$ exact discharges of fresh batteries, the optimum total intersite depth in the unconstrained-bandwidth model is

```math
D+(r-1)d_* .
```

The first discharge plus preparation costs at least $`D`$. Each subsequent discharge costs at least $`d_*`$. Preparing the intermediate rails once and reusing them attains the bound. The advantage concerns sequential reuse, and the formula excludes a final optional unpreparation.

## Approximate return

Suppose the circuit extracts work $`W`$ when started with catalyst $`\sigma_C`$, and returns the catalyst marginal within trace distance $`\epsilon`$ of $`\sigma_C`$. Trace distance is half the trace norm. For $`d\ge1`$, choose a positive integer $`k`$ with $`2kd\lt L`$. After $`t`$ runs with fresh batteries, the catalyst marginal differs from $`\sigma_C`$ by at most $`t\epsilon`$, by contractivity and the triangle inequality. Earlier output batteries may remain correlated with the catalyst, and every new input is an independent fresh battery. Since the normalized battery energy is an effect, mean residual occupation across the $`k`$ outputs is bounded by

```math
\bar q=p-\frac{W}{N\Delta}+\frac{k-1}{2}\epsilon .
```

The Gibbs comparison gives the same mean occupation bound for its $`k`$ outputs. Its initial entropy is $`kNh_2(p)+S(C)`$. Upper-bound the final catalyst entropy by $`M=\log_2\dim C`$, and bound total battery entropy by subadditivity and binary-entropy concavity. This gives

```math
kN\left[h_2(p)-h_2\!\left(\min\{\tfrac12,\bar q\}\right)\right]\le M-S(C).
```

If the return error is of order $`1/k`$ with a sufficiently small coefficient relative to the extracted fraction, this still forces memory of order $`k`$ per site. The estimate weakens when successive uses incur larger cumulative error.

### Finite-instance spectral bound

Set $`M_B=kN`$ and let $`\lambda_i`$ be the eigenvalues of the product Gibbs state on the $`M_B`$ comparison battery qubits, in decreasing order. For any pure component of the initial catalyst, the spectrum of the joint input is $`\{\lambda_i\}`$ padded by zeros. The projector onto all batteries in their ground state has joint rank $`\dim C`$. Maximizing its expectation over unitary changes of basis gives the sum of the largest $`\min\{\dim C,2^{M_B}\}`$ eigenvalues. This variational bound also holds for any mixture of catalyst inputs. The probability of at least one excitation is bounded by the mean total excitation. Consequently,

```math
M_B\bar q \ge 1-\sum_{i=1}^{\min\{\dim C,\,2^{M_B}\}}\lambda_i
       \ge \bigl(2^{M_B}-\dim C\bigr)_+\,p^{M_B}.
```

This is a finite-instance obstruction to arbitrarily accurate discharge and return below the exact memory threshold. At nonzero temperature the bound can decay rapidly with the number of battery qubits. A sharp finite-error frontier remains open.
