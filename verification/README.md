# Finite verification

Run from the repository root with Python 3.10 or newer and NumPy. The script uses no external data.

```sh
python -m pip install numpy
python verification/check_work_depth.py
```

The checks cover three parts of the construction and converse.

- **Schedules and resources.** For odd antipodal distances from 1 through 99, check the two alternating matchings, adjacent pairing at discharge, qubit disjointness in each intersite layer, and the two-layer onsite rotation. Count horizontal gates and the number crossing each half-ring cut. Check the per-bond scheduling bound for odd depth, the light-cone radius, and the equality between the repeated-use count and the number of intermediate registers. The depth range includes budgets larger than the original circuit depth.
- **Discharge and return.** At odd distances 1, 3, 5, and 7, evolve the register states through the parallel stages, rotate the output registers, and test against the all-zero battery and initial catalyst factors. The occupations are 0.013, 0.23, and 0.5.
- **Gibbs reference.** On six sites at depth one, apply the addressed circuit to a full vector containing both battery and catalyst, including each onsite SWAP. Replace the battery with each eigenvector of its product Gibbs reference and weight the outputs by the Gibbs spectrum. Check that every output battery is zero, the catalyst has an orthonormal set of output vectors spanning its local-register Hilbert space, and each catalyst-site occupation agrees with the actual run. The Gibbs entropy equals the initial catalyst's total correlation in this example.

The numerical state comparisons use an absolute tolerance of $`3\times10^{-13}`$. The theorem relies on the [proof](../science/frontier.md) for arbitrary ring sizes, return states, and circuits.
