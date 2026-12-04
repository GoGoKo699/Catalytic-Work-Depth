# Catalytic Work Depth

**How much reusable quantum memory buys a shorter work-extraction circuit?** On an odd-antipodal ring, the exact cost is $`\lfloor (L-1)/(2d)\rfloor`$ catalyst qubits per site for $`d`$ layers of nearest-neighbor gates, under a uniform memory budget.

The battery has twice $`L`$ sites, with odd $`L`$. Each antipodal pair is in a known pure state with thermal one-qubit marginals. The correlations that enable discharge are invisible to probes confined to sufficiently small regions. Under the stated cyclic control convention, full discharge puts every battery qubit in its ground state. The catalyst is independently initialized, energetically degenerate and returned exactly.

The circuit divides the native discharge into stages, runs them in parallel on the battery and stored intermediate states, then cycles the register labels at each site. The cycle uses at most two additional on-site SWAP layers. A converse allows arbitrary mixed catalysts and proves the memory cost by comparing repeated use with independent Gibbs batteries in the same light cones.

Charging preparation from a spatial product leaves the first discharge at the native depth. The catalyst is retained and shortens each subsequent discharge. The native and pipelined circuits also attain the same minimum intersite two-qubit gate count.

- [Exact frontier and partial work](science/frontier.md) gives the memory converse and an entropy bound on partial discharge.
- [Circuit and resource counts](science/circuit.md) gives the schedule, catalyst preparation and return.
- [Bandwidth and return error](science/robustness.md) bounds physical bond traffic and quantifies how the partial-work obstruction degrades with reuse error.
- [Model and circuit conventions](science/model.md) specifies the battery, allowed controls and work definition.
- [Related work](references/RELATED_WORK.md) places the result alongside locality bounds for thermodynamics and catalytic work extraction.

## Learn the project

Start with the [learning guide](learning/README.md), then follow the [30 milestones](learning/MILESTONES.md) from the Gibbs comparison to the exact return circuit.

## Reproduce the finite checks

```bash
python -m pip install numpy
python verification/check_work_depth.py
```

The [verification guide](verification/README.md) describes the checked cases and the analytical evidence for the general bounds.

## Scope

The depth frontier counts gates on disjoint qubits, with simultaneous gates permitted on different register pairs at the same physical bond. Catalyst preparation is a separate, one-time resource. The work figure is the battery energy drop under a cyclic drive. The model contains no explicit work-storage device or control-energy accounting.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
