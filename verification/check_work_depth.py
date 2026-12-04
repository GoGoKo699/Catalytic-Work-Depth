"""Check finite instances of the circuit and its resource accounting."""

from collections import Counter
from math import log2, sqrt

import numpy as np


SWAP = np.array([[1., 0, 0, 0], [0, 0, 1, 0],
                 [0, 1, 0, 0], [0, 0, 0, 1]])
TOLERANCE = 3e-13


def check_matching(edges, sites):
    endpoints = [site for edge in edges for site in edge]
    assert sorted(endpoints) == list(range(sites))
    assert all((right - left) % sites in (1, sites - 1)
               for left, right in edges)


def native_circuit(distance):
    """List alternating SWAP matchings, then the pair discharge matching."""
    sites = 2 * distance
    pair_at = [site % distance for site in range(sites)]
    layers = []
    for step in range((distance - 1) // 2):
        parity = step % 2
        edges = [(site, (site + 1) % sites)
                 for site in range(parity, sites, 2)]
        check_matching(edges, sites)
        for left, right in edges:
            pair_at[left], pair_at[right] = pair_at[right], pair_at[left]
        layers.append(("swap", edges))
    destinations = [[] for _ in range(distance)]
    for site, pair in enumerate(pair_at):
        destinations[pair].append(site)
    edges = [tuple(pair) for pair in destinations]
    check_matching(edges, sites)
    layers.append(("discharge", edges))
    return layers


def pipeline(layers, depth):
    """Parallel horizontal layers, with explicit addresses (register, site)."""
    stages = [layers[start:start + depth]
              for start in range(0, len(layers), depth)]
    schedule = []
    for step in range(min(depth, len(layers))):
        gates = []
        for register, stage in enumerate(stages):
            if step < len(stage):
                kind, edges = stage[step]
                gates.extend((kind, (register, left), (register, right))
                             for left, right in edges)
        schedule.append(gates)
    return stages, schedule


def onsite_swaps(registers):
    """Two disjoint reflections whose composition rotates all registers."""
    layers = []
    for offset in (0, 1):
        pairs = []
        for left in range(registers):
            right = (offset - left) % registers
            if left < right:
                pairs.append((left, right))
        layers.append(pairs)
    return layers


def check_schedule(distance, depth, layers):
    sites = 2 * distance
    stages, schedule = pipeline(layers, depth)
    repeats = (distance - 1) // (2 * depth)
    assert repeats == len(stages) - 1
    assert len(schedule) <= depth
    radius = repeats * depth
    causal_sites = {site % sites for site in range(-radius, radius + 1)}
    assert not any((site + distance) % sites in causal_sites
                   for site in causal_sites)
    assert 2 * (repeats + 1) * depth >= distance

    gate_count = 0
    bond_totals = Counter()
    for gates in schedule:
        endpoints = [address for _, left, right in gates
                     for address in (left, right)]
        assert len(endpoints) == len(set(endpoints))
        bonds = Counter(tuple(sorted((left, right)))
                        for _, (_, left), (_, right) in gates)
        assert max(bonds.values()) <= repeats + 1
        if depth % 2:
            assert max(bonds.values()) <= (len(stages) + 1) // 2
        assert all((right - left) % sites in (1, sites - 1)
                   for left, right in bonds)
        gate_count += len(gates)
        bond_totals.update(bonds)
    assert gate_count == distance * len(layers)
    for site in range(distance):
        opposite = site + distance
        cut_bonds = {tuple(sorted((index, (index + 1) % sites)))
                     for index in (site, opposite)}
        assert sum(bond_totals[bond] for bond in cut_bonds) == len(layers)
    positions = list(range(len(stages)))
    for swaps in onsite_swaps(len(stages)):
        endpoints = [register for pair in swaps for register in pair]
        assert len(endpoints) == len(set(endpoints))
        for left, right in swaps:
            positions[left], positions[right] = positions[right], positions[left]
    assert positions == [(i - 1) % len(stages) for i in range(len(stages))]


def pair_input(distance, occupation):
    state = np.zeros(2 ** (2 * distance))
    for pattern in range(2 ** distance):
        occupied = pattern.bit_count()
        basis = (pattern << distance) | pattern
        state[basis] = sqrt(occupation ** occupied *
                            (1 - occupation) ** (distance - occupied))
    return state


def gate_matrices(occupation):
    a, b = sqrt(1 - occupation), sqrt(occupation)
    discharge = np.array([[a, 0, 0, b], [0., 1, 0, 0],
                          [0., 0, 1, 0], [-b, 0, 0, a]])
    return {"swap": SWAP, "discharge": discharge}


def apply_gate(state, qubits, left, right, gate):
    shape = (2,) * qubits
    axes = [left, right]
    axes.extend(site for site in range(qubits) if site not in (left, right))
    basis = state.reshape(shape).transpose(axes).reshape(4, -1)
    out = (gate @ basis).reshape(shape).transpose(np.argsort(axes))
    return out.ravel()


def stage_inputs(distance, occupation, stages):
    sites = 2 * distance
    matrices = gate_matrices(occupation)
    state = pair_input(distance, occupation)
    inputs = []
    for stage in stages:
        inputs.append(state.copy())
        for kind, edges in stage:
            for left, right in edges:
                state = apply_gate(state, sites, left, right, matrices[kind])
    ground = np.zeros_like(state)
    ground[0] = 1.
    np.testing.assert_allclose(state, ground, atol=TOLERANCE, rtol=0)
    return inputs, ground


def check_state_return(distance, depth, occupation):
    """Evolve the factored state, retaining each evolving register."""
    sites = 2 * distance
    stages, schedule = pipeline(native_circuit(distance), depth)
    inputs, ground = stage_inputs(distance, occupation, stages)
    matrices = gate_matrices(occupation)
    output = list(inputs)
    for layer in schedule:
        for kind, (register, left), (_, right) in layer:
            output[register] = apply_gate(
                output[register], sites, left, right, matrices[kind]
            )
    # Complete on-site swaps exchange entire registers because the same
    # disjoint swap pattern is applied at every site.
    for layer in onsite_swaps(len(stages)):
        for left, right in layer:
            output[left], output[right] = output[right], output[left]
    for got, wanted in zip(output, [ground, *inputs[1:]]):
        np.testing.assert_allclose(got, wanted, atol=TOLERANCE, rtol=0)


def full_register_output(distance, inputs, schedule, matrices):
    """Apply addressed two-qubit gates to a single full-register vector."""
    sites = 2 * distance
    width = sites * len(inputs)
    state = inputs[0]
    for other in inputs[1:]:
        state = np.kron(state, other)
    for layer in schedule:
        for kind, (left_rail, left), (right_rail, right) in layer:
            state = apply_gate(
                state, width, left_rail * sites + left,
                right_rail * sites + right, matrices[kind]
            )
    for layer in onsite_swaps(len(inputs)):
        for left, right in layer:
            for site in range(sites):
                state = apply_gate(state, width, left * sites + site,
                                   right * sites + site, SWAP)
    return state.reshape(2 ** sites, -1)


def binary_entropy(p):
    return -p * log2(p) - (1 - p) * log2(1 - p) if 0 < p < 1 else 0.


def check_gibbs_reference(occupation):
    """Compare full discharge to its one-use thermal substitute on six sites."""
    distance, depth = 3, 1
    sites = 2 * distance
    levels = 2 ** sites
    stages, schedule = pipeline(native_circuit(distance), depth)
    inputs, _ = stage_inputs(distance, occupation, stages)
    matrices = gate_matrices(occupation)
    joint_output = full_register_output(distance, inputs, schedule, matrices)
    np.testing.assert_allclose(joint_output[0], inputs[1], atol=TOLERANCE, rtol=0)
    np.testing.assert_allclose(joint_output[1:], 0, atol=TOLERANCE, rtol=0)

    weights = []
    comparison_vectors = []
    for pattern in range(levels):
        eigenvector = np.zeros(levels)
        eigenvector[pattern] = 1.
        occupied = pattern.bit_count()
        weight = occupation ** occupied * (1 - occupation) ** (sites - occupied)
        output = full_register_output(
            distance, [eigenvector, inputs[1]], schedule, matrices
        )
        np.testing.assert_allclose(output[1:], 0, atol=TOLERANCE, rtol=0)
        comparison_vectors.append(output[0])
        weights.append(weight)
    vectors = np.stack(comparison_vectors)
    np.testing.assert_allclose(vectors @ vectors.T, np.eye(levels),
                               atol=TOLERANCE, rtol=0)
    assert np.linalg.matrix_rank(vectors) == levels
    assert min(weights) > 0
    probabilities = np.square(vectors).T @ np.array(weights)
    for site in range(sites):
        mask = 1 << (sites - 1 - site)
        actual = sum(value ** 2 for basis, value in enumerate(inputs[1])
                     if basis & mask)
        reference = sum(value for basis, value in enumerate(probabilities)
                        if basis & mask)
        np.testing.assert_allclose([actual, reference], occupation,
                                   atol=TOLERANCE, rtol=0)
    entropy = -sum(weight * log2(weight) for weight in weights)
    np.testing.assert_allclose(entropy, sites * binary_entropy(occupation),
                               atol=TOLERANCE, rtol=0)
    assert entropy <= log2(levels) + TOLERANCE


def main():
    schedule_checks = 0
    for distance in range(1, 100, 2):
        layers = native_circuit(distance)
        for depth in range(1, len(layers) + 3):
            check_schedule(distance, depth, layers)
            schedule_checks += 1

    occupations = (0.013, 0.23, 0.5)
    state_checks = 0
    for distance in (1, 3, 5, 7):
        for depth in range(1, (distance + 1) // 2 + 1):
            for occupation in occupations:
                check_state_return(distance, depth, occupation)
                state_checks += 1

    for occupation in occupations:
        check_gibbs_reference(occupation)
    print(f"{schedule_checks} schedule and resource checks passed")
    print(f"{state_checks} pure-state discharge and return checks passed")
    print(f"{len(occupations)} six-site Gibbs reference checks passed")


if __name__ == "__main__":
    main()
