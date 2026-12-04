# Project understanding map

The **12 background milestones** build the thermodynamic, spectral and geometric ingredients, then assemble the operating contract. The **18 narrative milestones** follow the converse, the constructive circuit and the resource accounting through to their shared conclusion.

The [Preskill bridge](BRIDGE.md) connects the educational anchor and a worked six-site example to the proof. The [science overview](../science/README.md) links the exact statements and their assumptions.

## Background and preliminaries

### M01 Local energy and cyclic work

**Central question.** What quantity can the circuit extract?

**Understanding target.** Interpret the sum of on-site excitation energies and compute extracted mean work as initial minus final battery energy. Identify why a returned degenerate register contributes zero net energy.

**Prerequisites.** None within this map.

**Conceptual connection.** A positive gap makes zero output energy equivalent to zero mean excitation at every site.

**Sources.** [Physical model](../science/model.md#a-locally-gibbs-battery).

### M02 The one-site Gibbs law

**Central question.** How does the inverse temperature specify the battery's local state?

**Understanding target.** Compute the thermal probabilities of an isolated two-level system and identify which temperatures give positive probability to both levels.

**Prerequisites.** [M01](#m01-local-energy-and-cyclic-work).

**Conceptual connection.** The same probability fixes the local excitation seen in both the actual battery and the comparison input.

**Sources.** [Physical model](../science/model.md#a-locally-gibbs-battery), [Preskill bridge](BRIDGE.md#thermal-locally-pure-globally).

### M03 Pure pairs with thermal endpoints

**Central question.** How can a pure battery have mixed local marginals?

**Understanding target.** Take the partial trace of one endpoint of a pure two-qubit pair, and locate the coherence that survives only in joint observations.

**Prerequisites.** [M02](#m02-the-one-site-gibbs-law).

**Conceptual connection.** The pair can look thermal locally while supplying pure correlations to the discharge circuit.

**Sources.** [Physical model](../science/model.md#a-locally-gibbs-battery).

### M04 Products of pairs and products of sites

**Central question.** Which regions have the same state for these two inputs?

**Understanding target.** Show that a region with at most one endpoint from every pair has independent Gibbs marginals, including regions that intersect many pairs.

**Prerequisites.** [M02](#m02-the-one-site-gibbs-law), [M03](#m03-pure-pairs-with-thermal-endpoints).

**Conceptual connection.** A product of pair states and a product of single-site states can agree on an entire region while having different global ranks.

**Sources.** [Physical model](../science/model.md#a-locally-gibbs-battery), [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M05 Pure output marginals

**Central question.** What does zero excitation tell us about the rest of the register?

**Understanding target.** Use positivity to infer that a qubit with zero excited occupation is in its ground state. Explain why a pure marginal implies a tensor product with its complement.

**Prerequisites.** [M01](#m01-local-energy-and-cyclic-work), [M03](#m03-pure-pairs-with-thermal-endpoints).

**Conceptual connection.** Ground-state output marginals exclude residual correlations that could otherwise carry support outside the catalyst.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M06 Rank as support dimension

**Central question.** Which capacity constraint follows from unitary evolution?

**Understanding target.** Apply rank invariance under unitary conjugation, multiplicativity of rank under tensor products and the dimension bound on rank.

**Prerequisites.** [M04](#m04-products-of-pairs-and-products-of-sites), [M05](#m05-pure-output-marginals).

**Conceptual connection.** Independent Gibbs inputs multiply support dimension, and a pure output factor contributes rank one.

**Sources.** [Frontier and converse](../science/frontier.md#full-extraction), [Preskill bridge](BRIDGE.md).

### M07 Entropy from local occupations

**Central question.** How can entropy be bounded when output excitation is positive?

**Understanding target.** Use unitary invariance and concavity under energy-basis dephasing to bound one-qubit entropy by the binary entropy of its excited occupation.

**Prerequisites.** [M01](#m01-local-energy-and-cyclic-work), [M02](#m02-the-one-site-gibbs-law), [M06](#m06-rank-as-support-dimension).

**Conceptual connection.** Binary entropy concavity turns a collection of local energy constraints into a bound in terms of a mean occupancy.

**Sources.** [Preskill bridge](BRIDGE.md#thermal-locally-pure-globally), [Frontier and converse](../science/frontier.md#partial-extraction).

### M08 Entropy and distributed correlations

**Central question.** What can local catalyst marginals conceal?

**Understanding target.** Use subadditivity to compare the sum of site entropies with the joint entropy. Relate their difference to correlations across sites and bound it by total log dimension.

**Prerequisites.** [M04](#m04-products-of-pairs-and-products-of-sites), [M07](#m07-entropy-from-local-occupations).

**Conceptual connection.** Under exact return, the catalyst can have the same site marginals in another experiment while its global entropy differs.

**Sources.** [Preskill bridge](BRIDGE.md#thermal-locally-pure-globally), [Frontier and converse](../science/frontier.md#partial-extraction).

### M09 Antipodes of a ring

**Central question.** Which balls can contain both ends of an antipodal pair?

**Understanding target.** Label the ring sites modulo twice the antipodal separation and relate path distance to radius. Prove that a ball of radius less than half the separation excludes complete pairs.

**Prerequisites.** [M03](#m03-pure-pairs-with-thermal-endpoints), [M04](#m04-products-of-pairs-and-products-of-sites).

**Conceptual connection.** The separation controls how long a local circuit can evolve before one output observable can depend on a full pair.

**Sources.** [Physical model](../science/model.md), [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M10 Intersite and on-site gate layers

**Central question.** What earns a step in the depth budget?

**Understanding target.** Distinguish a layer of gates between sites from operations inside one site, and account for disjoint qubit gates that share a site or a physical bond.

**Prerequisites.** [M09](#m09-antipodes-of-a-ring).

**Conceptual connection.** The distinction makes register width, geometric propagation and parallel gate bandwidth separately measurable.

**Sources.** [Physical model](../science/model.md#controls-and-exact-return), [Circuit construction](../science/circuit.md#resource-counts).

### M11 Backward support

**Central question.** Why can the final state at one site be computed from a small input region?

**Understanding target.** Conjugate an output observable backwards one layer at a time, cancel gates outside its current support and bound support growth by one edge per intersite layer.

**Prerequisites.** [M09](#m09-antipodes-of-a-ring), [M10](#m10-intersite-and-on-site-gate-layers).

**Conceptual connection.** The support statement applies to local battery projectors and any observable of the catalyst register at one site.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M12 The complete experimental contract

**Central question.** When is a distributed register reusable?

**Understanding target.** State the known battery input, the exact return of the complete catalyst state, the fresh independent input per use, the unitary gate restrictions and the work target.

**Prerequisites.** [M01](#m01-local-energy-and-cyclic-work), [M04](#m04-products-of-pairs-and-products-of-sites), [M08](#m08-entropy-and-distributed-correlations), [M10](#m10-intersite-and-on-site-gate-layers), [M11](#m11-backward-support).

**Conceptual connection.** The experimental contract connects the thermodynamic output, the geometry and the returned resource needed by the proof.

**Sources.** [Physical model](../science/model.md#controls-and-exact-return), [Frontier and converse](../science/frontier.md).

## Narrative and innovation

### M13 Compare two initializations

**Central question.** Why introduce a comparison input with higher rank?

**Understanding target.** Write the actual input and the product Gibbs comparison with the same initial catalyst and the same prescribed gates.

**Prerequisites.** [M04](#m04-products-of-pairs-and-products-of-sites), [M06](#m06-rank-as-support-dimension), [M12](#m12-the-complete-experimental-contract).

**Conceptual connection.** A reference with equivalent short-range data can turn exact work extraction into a rank constraint.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison), [Preskill bridge](BRIDGE.md#what-the-first-proof-uses).

### M14 Repeat with fresh battery rails

**Central question.** How can successive uses be represented by one circuit?

**Understanding target.** Stack separate fresh batteries and couple each in turn to the persistent catalyst. Track the catalyst marginal in the actual experiment and keep prior output rails in the unitary description.

**Prerequisites.** [M12](#m12-the-complete-experimental-contract), [M13](#m13-compare-two-initializations).

**Conceptual connection.** Fresh-input independence ensures every actual use sees the prescribed catalyst state. The comparison circuit runs on its own outputs without a restoration step.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M15 Count the allowed repetitions

**Central question.** How long can the comparison remain local?

**Understanding target.** Derive the largest number of uses for which the total intersite depth obeys the no-complete-pair condition. Interpret the depth case where this count is zero.

**Prerequisites.** [M09](#m09-antipodes-of-a-ring), [M11](#m11-backward-support), [M14](#m14-repeat-with-fresh-battery-rails).

**Conceptual connection.** The dividing line yields the same integer that will count intermediate registers in the construction.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison), [Circuit construction](../science/circuit.md#split-the-circuit-into-parallel-stages).

### M16 Match all required marginals

**Central question.** Which outputs agree across the two experiments?

**Understanding target.** Apply the backward-support restriction to each output energy observable and to all observables on a final catalyst site, using the product structure across input rails.

**Prerequisites.** [M04](#m04-products-of-pairs-and-products-of-sites), [M11](#m11-backward-support), [M13](#m13-compare-two-initializations), [M15](#m15-count-the-allowed-repetitions).

**Conceptual connection.** Local equality supplies enough information for the converse even when the two joint outputs differ.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M17 Force the comparison batteries to be pure

**Central question.** Where can the comparison input's original rank go?

**Understanding target.** Show that complete discharge in the actual experiment implies that all comparison output battery qubits are in the ground state. Factor those pure qubits from the joint output.

**Prerequisites.** [M05](#m05-pure-output-marginals), [M13](#m13-compare-two-initializations), [M16](#m16-match-all-required-marginals).

**Conceptual connection.** The comparison circuit moves all of its support dimension to the final catalyst register.

**Sources.** [Frontier and converse](../science/frontier.md#repeated-use-comparison).

### M18 Read the dimension inequality

**Central question.** How many catalyst qubits are required by repeated discharge?

**Understanding target.** Compute the comparison input rank and use the pure battery output to bound the total catalyst capacity. Specialize this to a uniform qubit budget per site.

**Prerequisites.** [M06](#m06-rank-as-support-dimension), [M14](#m14-repeat-with-fresh-battery-rails), [M17](#m17-force-the-comparison-batteries-to-be-pure).

**Conceptual connection.** The bound covers initially mixed or spatially correlated catalysts. Initial catalyst rank can further tighten the dimension inequality.

**Sources.** [Frontier and converse](../science/frontier.md#full-extraction).

### M19 Allow partial discharge

**Central question.** What does the comparison prove when the battery retains some energy?

**Understanding target.** Apply subadditivity to the comparison outputs and use local excitation and entropy bounds. Express the resulting work constraint in terms of the catalyst's input correlations.

**Prerequisites.** [M07](#m07-entropy-from-local-occupations), [M08](#m08-entropy-and-distributed-correlations), [M16](#m16-match-all-required-marginals), [M18](#m18-read-the-dimension-inequality).

**Conceptual connection.** With a product catalyst the correlation term vanishes, so the comparison already rules out positive extraction whenever it permits at least one repeat.

**Sources.** [Frontier and converse](../science/frontier.md#partial-extraction), [Preskill bridge](BRIDGE.md#what-the-first-proof-uses).

### M20 Follow one endpoint through alternating SWAPs

**Central question.** How does a short regular routing rule move long pairs?

**Understanding target.** Track an even site and an odd site through the alternating bond matchings, including the seam, and determine their opposite directions of travel.

**Prerequisites.** [M09](#m09-antipodes-of-a-ring), [M10](#m10-intersite-and-on-site-gate-layers), [M12](#m12-the-complete-experimental-contract).

**Conceptual connection.** Odd antipodal distance gives the two endpoints opposite parity, allowing one path from a long pair to a neighboring pair.

**Sources.** [Circuit construction](../science/circuit.md#bring-antipodal-partners-together).

### M21 Discharge neighboring pairs

**Central question.** What circuit maps the routed battery to the global ground state?

**Understanding target.** Use the known pair preparation to construct an inverse unitary on each adjacent pair. Count the depth from alternating SWAPs plus the final pair layer.

**Prerequisites.** [M03](#m03-pure-pairs-with-thermal-endpoints), [M05](#m05-pure-output-marginals), [M20](#m20-follow-one-endpoint-through-alternating-swaps).

**Conceptual connection.** A complete native circuit exists before any catalytic memory is supplied, and its intermediate states are well defined.

**Sources.** [Circuit construction](../science/circuit.md#bring-antipodal-partners-together).

### M22 Choose circuit stages

**Central question.** How many stages does the native circuit need at a chosen depth?

**Understanding target.** Partition the native sequence into consecutive stages of at most the requested intersite depth, and relate the stage count to the repetition count in the converse.

**Prerequisites.** [M15](#m15-count-the-allowed-repetitions), [M21](#m21-discharge-neighboring-pairs).

**Conceptual connection.** Each stage covers a later part of a fixed circuit. Running the stages in parallel therefore requires storing their corresponding input states.

**Sources.** [Circuit construction](../science/circuit.md#split-the-circuit-into-parallel-stages), [Frontier and converse](../science/frontier.md#full-extraction).

### M23 Stock the intermediate states

**Central question.** What must each catalyst rail hold at initialization?

**Understanding target.** Associate each auxiliary rail with the native circuit state just before its stage, then account for each stored qubit at each site and for the initial preparation separately.

**Prerequisites.** [M21](#m21-discharge-neighboring-pairs), [M22](#m22-choose-circuit-stages).

**Conceptual connection.** The catalyst stores known many-body states that make simultaneous stage updates possible.

**Sources.** [Circuit construction](../science/circuit.md#split-the-circuit-into-parallel-stages).

### M24 Return the catalyst by shifting rails

**Central question.** What restores those states after the simultaneous updates?

**Understanding target.** Track every rail through one stage and the following cyclic on-site relabeling. Explain why the final battery state lands on the battery rail and each intermediate state lands on its original catalyst rail.

**Prerequisites.** [M10](#m10-intersite-and-on-site-gate-layers), [M22](#m22-choose-circuit-stages), [M23](#m23-stock-the-intermediate-states).

**Conceptual connection.** The circuit returns the entire catalyst state, so it can be applied again to a fresh input without rebuilding the intermediate states.

**Sources.** [Circuit construction](../science/circuit.md#split-the-circuit-into-parallel-stages), [Preskill bridge](BRIDGE.md#six-sites-and-one-reuse-qubit-per-site).

### M25 Work through six sites

**Central question.** What does the full mechanism look like with one auxiliary rail?

**Understanding target.** Trace the three initial pairs through one SWAP layer, discharge their routed states on a second rail and finish by exchanging rails on-site. Compute the matching lower bound for this case.

**Prerequisites.** [M18](#m18-read-the-dimension-inequality), [M20](#m20-follow-one-endpoint-through-alternating-swaps), [M21](#m21-discharge-neighboring-pairs), [M24](#m24-return-the-catalyst-by-shifting-rails).

**Conceptual connection.** This example shows how one intersite layer with an auxiliary rail executes two distinct parts of a two-layer native discharge.

**Sources.** [Preskill bridge](BRIDGE.md#six-sites-and-one-reuse-qubit-per-site), [Circuit construction](../science/circuit.md#bring-antipodal-partners-together).

### M26 Match the depth and memory frontier

**Central question.** Why is the construction optimal for each depth in the model?

**Understanding target.** Compare the number of stored stages with the uniform catalyst capacity required by the repeated-use rank inequality, including the zero-memory and zero-intersite-depth cases.

**Prerequisites.** [M18](#m18-read-the-dimension-inequality), [M22](#m22-choose-circuit-stages), [M24](#m24-return-the-catalyst-by-shifting-rails), [M25](#m25-work-through-six-sites).

**Conceptual connection.** The two arguments express opposite directions of the same integer law: repeated runs consume a support budget in the comparison, and intermediate rails realize it.

**Sources.** [Frontier and converse](../science/frontier.md#full-extraction), [Circuit construction](../science/circuit.md#resource-counts).

### M27 Account for bandwidth and preparation

**Central question.** What resources make the intersite speedup physically meaningful?

**Understanding target.** Track on-site permutation depth, finite circuit gate counts, across-bond parallelism and one-off catalyst preparation. Explain why width alone can leave an intersite cut throughput bound.

**Prerequisites.** [M10](#m10-intersite-and-on-site-gate-layers), [M23](#m23-stock-the-intermediate-states), [M24](#m24-return-the-catalyst-by-shifting-rails), [M26](#m26-match-the-depth-and-memory-frontier).

**Conceptual connection.** The tradeoff describes a controller with disjoint-qubit parallelism. A fixed number of gate positions per bond is a further hardware constraint.

**Sources.** [Circuit construction](../science/circuit.md#resource-counts), [Bandwidth and imperfect return](../science/robustness.md).

### M28 Track imperfect return

**Central question.** How would a per-use catalyst error affect the repeated-use comparison?

**Understanding target.** Explain how trace-distance contractivity and the triangle inequality control the deviation of the catalyst state over repeated applications. Identify the role of an output-energy error in an entropy bound.

**Prerequisites.** [M14](#m14-repeat-with-fresh-battery-rails), [M16](#m16-match-all-required-marginals), [M19](#m19-allow-partial-discharge), [M26](#m26-match-the-depth-and-memory-frontier).

**Conceptual connection.** The exact rank argument uses pure output. A small tail of excited probability changes the support conditions, which motivates a bound based on energy and entropy.

**Sources.** [Bandwidth and imperfect return](../science/robustness.md), [Frontier and converse](../science/frontier.md#partial-extraction).

### M29 Evaluate scope and evidence

**Central question.** Which checks support the proof and which questions remain distinct?

**Understanding target.** Connect finite circuit and light-cone checks to the general construction and converse. State the assumptions about odd separation, finite positive Gibbs occupations, returned memory and available gate scheduling.

**Prerequisites.** [M25](#m25-work-through-six-sites), [M26](#m26-match-the-depth-and-memory-frontier), [M27](#m27-account-for-bandwidth-and-preparation), [M28](#m28-track-imperfect-return).

**Conceptual connection.** The finite cases can detect layout, counting and boundary errors. The symbolic arguments establish the result across all allowed sizes.

**Sources.** [Science overview](../science/README.md), [Circuit construction](../science/circuit.md#resource-counts), [Frontier and converse](../science/frontier.md), [Bandwidth and imperfect return](../science/robustness.md).

### M30 Explain the complete work-depth result

**Central question.** How do locality, entropy and reuse fit together?

**Understanding target.** Explain what the short circuit can read, how repetition forces a rank cost, why staged swap routing attains that cost, and which assumptions matter if the task changes.

**Prerequisites.** [M12](#m12-the-complete-experimental-contract), [M19](#m19-allow-partial-discharge), [M26](#m26-match-the-depth-and-memory-frontier), [M27](#m27-account-for-bandwidth-and-preparation), [M28](#m28-track-imperfect-return), [M29](#m29-evaluate-scope-and-evidence).

**Conceptual connection.** The causal comparison, physical protocol and resource accounting together characterize the operational result.

**Sources.** [Science overview](../science/README.md), [Frontier and converse](../science/frontier.md), [Circuit construction](../science/circuit.md).
