# Related work

## Thermal correlations and restricted work

Hokkyo and Ueda's [universal ergotropy bound](https://doi.org/10.1103/PhysRevLett.134.010406) uses local athermality and local entropy decrease to limit extraction in isolated many-body systems. Their [thermodynamic hierarchy](https://arxiv.org/abs/2608.31001), in particular Theorems 2–3 and Eq. (15), uses entangled pairs to demonstrate work hidden by limited duration or connectivity. The antipodal test geometry and interpretation of accessible correlations are direct antecedents. Their example concerns infinite-temperature local reductions and work relative to an interacting spin Hamiltonian. Here the pairs have finite-temperature Gibbs marginals for a sum of on-site energies. An exact-return catalyst is supplied, and repeated use converts the matching locality observation into an exact dimension converse.

## Catalysts and control cost

Arora, Chakraborty, Cojocaru, Saminathan and Singh study [catalytic computational ergotropy](https://arxiv.org/abs/2609.40323). Their extraction circuits are constrained by efficient uniform generation, with separation results using random-oracle access and bounded initialized working space. We use one known family of batteries and count nearest-neighbor layers, catalyst capacity and per-bond traffic. The lower bounds apply without a computational hardness assumption. The catalyst is returned on the designated battery state.

Stephen, Nandkishore and Zhang give [exact many-body catalysts for phase conversion](https://doi.org/10.1103/PRXQuantum.6.020353). Their construction uses a locality-preserving operation and its inverse on two layers, with a symmetry constraint and an invariant catalyst. It shows how costly catalyst preparation can be amortized. Our construction stores a sequence of concrete intermediate battery states and advances them by an on-site cyclic permutation. The proof gives an exact amortized depth with a charged preparation from a spatial product.

Lipka-Bartosik and Skrzypczyk use [cyclic rearrangement in quantum catalysis](https://doi.org/10.1103/PhysRevLett.127.080502) and discuss catalytic activation. We use register rearrangement to apply consecutive segments of a known discharge circuit in parallel, and return the catalyst as a joint state across the ring.

## Related project in the portfolio

[Catalytic Quantum Routing](https://github.com/GoGoKo699/Catalytic-Quantum-Routing/blob/20a9c612f62e3d87905e378eae5032c3337f6075/science/exact_capacity.md) bounds the returned capacity needed to translate arbitrary quantum data across a ring. Its task preserves data entanglement with external references and uses a cut-entropy argument. Our fixed-input discharge instead compares repeated uses on battery states that agree on local reductions. The analogous resource is finite returned workspace, with a distinct result and proof.

## Read the sources

See the [bibliography](references.bib) for BibTeX entries and the [learning bridge](../learning/BRIDGE.md) for the entropy conventions. The comparisons above use the stated results and model sections of the cited papers.
