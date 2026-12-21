# Quantum Deletion Capacity

**How much shared entanglement does it take to halve the cost of losing the positions of missing qubits?** About half a shared Bell pair per bit of deletion-pattern entropy, to leading order.

Send one string of $`n`$ qubits. Each disappears independently with probability $`p`$. The survivors arrive in order and the receiver learns only the final length. Write $`h=h_2(p)`$ for the binary entropy in bits. With at most $`e`$ shared Bell pairs per input qubit, the [capacity law](science/assistance-tradeoff.md) is

```math
Q_e(p;2)=1-\max\{h-e,h/2\}+O(p).
```

The error term is uniform in $`e\ge0`$. First take long codes with vanishing half-diamond error at fixed $`p,e`$, then let $`p\downarrow0`$. The assistance can shrink with $`p`$. The bound covers arbitrary collective encoders and decoders.

| Initial assistance per qubit | Leading rate loss per qubit |
|---|---|
| None | $`h`$ |
| $`h/4`$ shared pairs | $`3h/4`$ |
| $`h/2`$ shared pairs or more | $`h/2`$ |

## Main results

For fixed carrier dimension $`d\ge2`$, let $`a=\log_2 d`$. Bound the initial Schmidt rank by $`2^{ne}`$. Uniformly in this budget,

```math
\begin{aligned}
A&=(1-2p)a-h,\\
B&=(1-p)a-h/2,\\
Q_e(p;d)&=\min\{A+e,B\}+O_d(p).
\end{aligned}
```

The direct code reaches the unrestricted lower bound $`B`$ at budget $`pa+h/2`$ for small $`p`$. The [explicit bounds](science/assistance-tradeoff.md#capacity-bounds) leave the linear correction and exact saturation budget open.

With unrestricted assistance, the [finite-block result](science/coding-theorems.md) also covers exactly $`k`$ uniformly located deletions. Hiding the location of just one deletion costs an additional $`\tfrac12\log_2 n+O(1)`$ logical qubits at any fixed target error strictly between zero and one.

## How the budget enters

1. **Encode one whole string.** Combine the message with the sender's halves of the shared pairs in a fixed isometry selected by averaging. More shared pairs improve decoupling from the lost systems, but the encoded input must still fit in the same string.
2. **Recover by final length.** For each length, the receiver uses the survivors and its halves of the pairs to recover the message. Restricting to a common subspace costs at most one logical qubit and protects inputs entangled with any reference.
3. **Bound every code.** Only in the converse, reveal lengths of shorter blocks. Each block arrives intact with probability at least one-half. The [alignment estimate](science/alignment-spectrum.md) controls how much a nonuniform encoding can gain on the others. The extra length information affects only the linear remainder.

## Read the science

| Question | Authoritative account |
|---|---|
| What channel, assistance and error criterion are allowed? | [Operational model](science/model.md) |
| Why can hidden deletion patterns not all become indistinguishable to the converse? | [Alignment geometry and the Choi spectrum](science/alignment-spectrum.md) |
| How do the unassisted and limited budgets compare? | [Assistance tradeoff](science/assistance-tradeoff.md) |
| What is proved with unlimited assistance? | [Coding theorems](science/coding-theorems.md) |
| What does the synchronization cost mean, and how do the resources enter? | [Interpretation and worked example](science/interpretation.md) |
| Which ideas are inherited, and what is added? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Which finite statements can be reproduced? | [Verification](verification/README.md) |

The [science entrypoint](science/README.md) follows the proof dependencies. The [LLM reading guide](llms.txt) maps specific questions to the same authoritative files.

## Learn the project

The learning route starts from Mark M. Wilde's *Quantum Information Theory* and connects its communication protocols, entropy inequalities and packing method to ordered deletions. The [anchor guide](learning/anchor.md) identifies the exact source version, useful sections and changes of notation.

The [guided bridge](learning/bridge.md) follows a four-carrier example from lost positions to the spectral bound, then explains how that bound meets an achievable communication rate. The [30-milestone map](learning/milestones.md) organizes the background and the project's argument into a dependency-ordered route. The [learning entrypoint](learning/README.md) connects these paths to the full proofs.

## Proof mechanism

The normalized Choi state of uniform $`k`$-deletion obeys

```math
\|J_{n,k}\|_\infty
\le\frac{C_d^k}{d^k\binom nk}.
```

Its complementary Gram matrix consists of permutation blocks weighted by disagreements between survivor ranks. Counting mismatch runs bounds the total overlap with any fixed deletion pattern. A completely positive comparison with a replacer then controls every entanglement-assisted encoder. At the unlimited endpoint, a separate Weyl code and collective support measurement transmit the teleportation correction labels through the deletion channel itself.

The order-preserving overlap geometry has a direct antecedent in [ordered Hayden–Preskill recovery](references/RELATED_WORK.md#ordered-haydenpreskill-recovery). The uniform spectral estimate and its transmission-rate consequence are the additional results developed here.

## Reproduce the finite checks

Install the dependency and run the suite from the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The suite constructs small Kraus matrices directly and checks the Gram-block identity, normalization, scalar spectral reduction and finite row sums. It also checks the two-qubit coding moment, the simulation of the environment, and the assistance budget calculations. These checks support their enumerated cases. The universal converse and capacity asymptotics depend on the analytical proofs.

## Scope

The rate charges every input carrier, including any internal markers. The model supplies the final output length but no deleted-position flags, arrival-time labels, internal frame boundaries or feedback. There is no free classical message channel. The results are information-theoretic. Efficient decoding and exact capacity at a general positive deletion probability remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
