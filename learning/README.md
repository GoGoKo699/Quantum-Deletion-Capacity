# Learning the quantum deletion-capacity result

The central question is how much quantum communication is lost when missing carriers also hide their original positions. This route connects entanglement-assisted communication to the alignment geometry that determines the leading cost of that uncertainty.

The selected educational anchor is **Mark M. Wilde, _Quantum Information Theory_, second edition (2017)**, using the pinned author manuscript [_From Classical to Quantum Shannon Theory_, arXiv:1106.1445v8, 14 July 2019](https://arxiv.org/abs/1106.1445v8). Its unit protocols, entropy inequalities, packing argument and communication tradeoffs supply the background. The project's own science files supply the ordered-deletion spectrum and the direct coding argument for one transmitted string.

## Reading routes

| Purpose | Starting point |
|---|---|
| Locate the selected Wilde sections and translate notation | [Educational anchor](anchor.md) |
| Follow a concrete example into the main proof ideas | [Source-to-project bridge](bridge.md) |
| See the complete conceptual dependency structure | [Thirty-milestone map](milestones.md) |
| Read exact definitions, theorem statements, and proofs | [Scientific account](../science/README.md) |
| Separate inherited tools from the additional result | [Related work and attribution](../references/RELATED_WORK.md) |

The [bridge](bridge.md) is a connected first route through the physical task, a four-qubit example, and the two coding directions. The [milestone map](milestones.md) gives stable understanding targets and dependencies for the same story. Each record points to the canonical statement, proof, or example, so a reader can move directly from a conceptual question to the scientific account.

## Why the map has two phases

The map contains exactly **M01–M30**, allocated as **12 background/preliminaries milestones** and **18 narrative/innovation milestones**. This allocation follows the proof's structure. Twelve targets assemble the quantum objects, communication resources, error criterion, and coding language into the complete operational problem. The longer second phase follows the deletion-specific chain: individual pattern overlaps, a uniform spectral estimate, bounds for every encoder, an explicit construction, and the asymptotic interpretation.

| Part of the map | Conceptual development |
|---|---|
| [M01–M06](milestones.md#m01) | Individual carriers and quantum channels become the state representations and spectral quantities used in the proof. |
| [M07–M12](milestones.md#m07) | Entanglement, communication conversions, errors, and packing assemble into one precise capacity problem. |
| [M13–M20](milestones.md#m13) | A local overlap between two deletion patterns becomes an operator-norm bound uniform in block length and deletion count. |
| [M21–M26](milestones.md#m21) | That bound and a one-string construction determine finite-block transmission limits, including the fixed-error sparse-deletion law. |
| [M27–M30](milestones.md#m27) | Start with the unrestricted rate, then compare the quantum code and block-count upper bound at every budget. |

Each phase moves from local objects to a global synthesis. The milestones describe the project's core scientific story; specialist calculations remain in the linked proofs.

## The result and the model travel together

For qubits write $`h=h_2(p)`$, the uncertainty in bits about whether one qubit disappears. With $`e`$ shared Bell pairs per input qubit and vanishing half-diamond error, the [capacity law](../science/assistance-tradeoff.md) reads

```math
Q_e(p;2)=1-\max\{h-e,h/2\}+O(p).
```

First take long codes at fixed $`p,e`$, then examine small $`p`$. The uniform remainder allows the budget to vary with $`p`$. At zero assistance the leading loss is $`h`$. At half a shared Bell pair per bit of pattern entropy, the leading loss is $`h/2`$, the unlimited-assistance value.

The receiver obtains all survivors in order and their final length. Every marker is charged. The [operational model](../science/model.md) excludes timing labels, internal boundaries, feedback and message-bearing side channels. The converse temporarily grants extra counts to upper-bound this task. The code never uses those counts.

The [finite-block result](../science/coding-theorems.md) for a sparse deletion count assumes unlimited assistance and fixed target error strictly between zero and one. Its strong converse for independent deletions applies above the explicit unrestricted upper bound. The budget-dependent converse addresses vanishing error. Exact capacity at general positive deletion probabilities remains open.
