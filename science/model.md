# Battery and control model

## A locally Gibbs battery

Take a ring of $`N=2L`$ sites indexed modulo $`N`$, where $`L`$ is odd. At each site there is one battery qubit and a finite catalyst register $`C_x`$. The battery Hamiltonian is

```math
H_B = \Delta\sum_{x=0}^{N-1}|1\rangle\!\langle 1|_{B_x},
\qquad \Delta>0.
```

Let $`0\lt p\leq 1/2`$ and define

```math
|\psi\rangle=\bigotimes_{x=0}^{L-1}
\left(\sqrt{1-p}\,|00\rangle+\sqrt p\,|11\rangle\right)_{B_xB_{x+L}},
\qquad
\tau=(1-p)|0\rangle\!\langle0|+p|1\rangle\!\langle1|.
```

For any subset of sites containing at most one end of each antipodal pair, the reduced battery state is the corresponding tensor power of $`\tau`$. In particular, a ball of radius $`r`$ around one site has this property when $`2r\lt L`$. The full battery is pure and has energy $`Np\Delta`$. The comparison state $`\tau^{\otimes N}`$ has the same energy and local reductions within those balls. Its global rank is $`2^N`$ because $`\tau`$ has both eigenvalues positive. The single-site state is Gibbs at inverse temperature $`\beta=\ln((1-p)/p)/\Delta`$, including infinite temperature at $`p=1/2`$.

## Controls and exact return

A protocol is a unitary circuit on the battery and the catalyst $`C=\bigotimes_x C_x`$. The initial state is $`|\psi\rangle\!\langle\psi|_B\otimes\sigma_C`$. Catalyst registers can share an arbitrary mixed or pure correlated state $`\sigma_C`$, supplied independently of the battery. Their Hamiltonian is zero. They are the only additional quantum storage used by the circuit. Measurements, discards, and resets are outside this model.

An intersite layer consists of gates between adjacent ring sites, with disjoint qubit supports in the attaining circuit. Distinct gates can meet the same site or cross the same bond when they use distinct qubits. On-site unitaries can appear between intersite layers and do not increase the horizontal depth. The converse also covers arbitrary gates on one site or two adjacent sites when each layer expands spatial support by at most one site. With finite per-bond capacity the gate count across a bond is a separate resource.

The extracted work is the decrease in expected battery energy under cyclic control,

```math
W=Np\Delta-\operatorname{Tr}(H_B\rho'_B).
```

The Hamiltonian at the end is the same as at the start. The control unitary can exchange energy with the battery through the external drive. Full extraction is $`W=Np\Delta`$ and forces $`\rho'_B=|0\rangle\!\langle0|^{\otimes N}`$, since $`H_B`$ has a unique zero-energy eigenstate.

Exact return means $`\rho'_C=\sigma_C`$ for the designated battery input. The proof permits correlations between the output battery and catalyst at partial work. At full work, the battery is pure and factors automatically. The construction returns a pure catalyst in product with the battery. In a repeated use the catalyst remains installed, while each new battery is independently prepared in $`|\psi\rangle`$.

## Resources

The horizontal depth is the number $`d`$ of intersite layers. Catalyst capacity is $`\log_2\dim C=\sum_x\log_2\dim C_x`$ qubits in total. The uniform model gives each site $`m`$ catalyst qubits, so the total capacity is $`Nm`$. The exact frontier treats this uniform budget. The lower bound also holds for the total capacity of a nonuniform layout. The construction accounts separately for the one-time preparation circuit, per-use on-site depth, and intersite two-qubit gates. [See the circuit resource counts.](circuit.md)
