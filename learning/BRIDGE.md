# From quantum entropy to catalytic work extraction

**Educational anchor.** John Preskill, *Quantum Information*, Chapter 10, “Quantum Shannon Theory,” June 2025 draft. Read section 10.2.1 around Eqs. (10.63)–(10.70) for unitary invariance, entropy bounds, subadditivity and mutual information. Read section 10.2.5 around Eqs. (10.92)–(10.93) for Gibbs populations and free energy. [Author-hosted chapter](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf)

## Thermal locally, pure globally

The one-qubit Hamiltonian is $`\Delta|1\rangle\langle1|`$. If $`p`$ is its thermal excitation probability, the pair $`\sqrt{1-p}|00\rangle+\sqrt p|11\rangle`$ has the Gibbs probabilities $`1-p,p`$ at either end. Tracing out one end removes the coherence between the two terms. The whole pair remains pure. Therefore a collection of sites that contains at most one end of every pair has the same density operator as an independent Gibbs collection.

A battery qubit with excited occupation $`q`$ has entropy at most $`h_2(q)`$. Averaging the state and its conjugation by the Pauli Z operator dephases it in the energy basis. Concavity makes the entropy of the dephased state at least that of the original. The probabilities of the dephased state are $`1-q,q`$. We use bits for all entropies, so one qubit contributes at most one bit.

## What the first proof uses

Pull one output observable backwards through $`kd`$ intersite layers. Its support lies within graph distance $`kd`$ of the output site. As long as $`2kd\lt L`$, replacing all fresh battery inputs by independent Gibbs qubits leaves that observable's expectation unchanged. The initial catalyst enters unchanged in both experiments.

If every output qubit has energy zero, the entire output battery is pure and all the joint comparison state's rank must fit in the catalyst. For partial work use entropy instead. The Gibbs comparison carries entropy on every input battery qubit. The output batteries have smaller mean excitation and therefore collectively can hold less entropy. Subadditivity forces the difference into the catalyst's global entropy while its local marginals remain fixed. The available increase is bounded by the catalyst's initial total correlation. See the [frontier proof](../science/frontier.md).

## Six sites and one reuse qubit per site

Number the sites zero through five. The original pairs lie at $`(0,3),(1,4),(2,5)`$. SWAP gates on $`(0,1),(2,3),(4,5)`$ bring them to $`(1,2),(3,4),(5,0)`$. Call this intermediate state $`|\psi_1\rangle`$. One further intersite layer discharges those pairs.

Initialize the catalyst rail in $`|\psi_1\rangle`$. In one intersite layer, move the battery pairs on their rail and discharge the catalyst pairs on the other rail. Swapping the two rails at each site leaves the battery at zero energy and restores the catalyst. In the comparison experiment the six Gibbs input qubits have rank $`2^6`$, and one catalyst qubit per site supplies exactly that much joint dimension. The [circuit account](../science/circuit.md) gives the general schedule and the [milestone map](MILESTONES.md) connects the two halves of the argument.
