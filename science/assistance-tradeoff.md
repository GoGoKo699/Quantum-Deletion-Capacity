# How much shared entanglement pays for synchronization?

For a qubit string with rare independent deletions, an unassisted code loses one leading qubit of rate per bit of positional uncertainty. Unlimited preshared entanglement halves that loss. We determine the transition between these regimes, including budgets that shrink with the deletion probability.

## Capacity bounds

Use the [one-string model](model.md#initial-entanglement-budget). Fix the carrier dimension $`d\ge2`$. For each fixed $`p`$ and $`e\ge0`$, take long codes of vanishing half-diamond error with initial Schmidt rank at most $`2^{ne}`$. Write $`\mathstrut Q_e`$ for this capacity in logical qubits per supplied carrier. The receiver observes the total surviving length. Define

```math
\begin{aligned}
a&=\log_2 d,\qquad h=h_2(p),\\
A&=(1-2p)a-h,\\
B&=(1-p)a-h/2,\\
b&=B-A=pa+h/2.
\end{aligned}
```

**Theorem.** For $`0\lt p\le1/2`$, put $`L=\lfloor1/(2p)\rfloor`$ and let $`\mathstrut H_L`$ be the entropy in bits of a binomial random variable with parameters $`\mathstrut L,p`$. With $`C_d=6/(1-1/d)^3`$ from the [alignment bound](alignment-spectrum.md), set

```math
\Delta=p\log_2 C_d+H_L/L.
```

Then

```math
\begin{aligned}
Q_e&\ge\max\{0,\min\{A+e,B\}\},\\
Q_e&\le A+e+\Delta,\\
Q_e&\le U_d(p)\le B+\tfrac p2\log_2 C_d.
\end{aligned}
```

Here $`U_d`$ is the [unlimited-assistance upper bound](coding-theorems.md#capacity-sandwich). The direct bound also holds for larger $`p`$, with zero rate always possible. At $`p=0`$ the capacity is $`a`$ at every budget.

The count has mean at most one-half. Comparing by nonnegative relative entropy with the geometric distribution having probabilities $`(2/3)3^{-j}`$ for $`\mathstrut j\ge0`$ gives

```math
H_L\le\log_2(3/2)+\tfrac12\log_2 3.
```

Since $`L\ge1/(4p)`$, we obtain, **uniformly over all budgets** as $`p\downarrow0`$,

```math
Q_e=A+\min\{e,b\}+O_d(p).
```

In particular, for $`e=\alpha h_2(p)`$ with fixed $`\alpha\ge0`$,

```math
a-Q_e=\max\{1-\alpha,1/2\}\,h_2(p)+O_d(p).
```

The construction reaches the unlimited-assistance lower bound at budget $`b`$. For small $`p`$, any budget reaching within $`O_d(p)`$ of the unlimited capacity must be at least $`b-O_d(p)`$. The exact saturation point and the linear term in the rate remain undetermined.

## One encoder for every likely length

The construction uses [one-shot decoupling](../references/RELATED_WORK.md#assistance-and-decoupling). Make a rank-$`r`$ maximally entangled pair, with the receiver's half denoted by $`\mathstrut T`$. For message dimension $`\mathstrut K`$, require $`Kr\le D=d^n`$. Embed the message and sender's half into the first $`\mathstrut Kr`$ input dimensions and apply one unitary $`\mathstrut U`$ chosen by Haar averaging. The averaging selects a fixed code known to both parties. No seed or code choice needs to be transmitted.

For a given deletion count $`k`$, denote the [complementary channel](alignment-spectrum.md#1-channel-and-normalization) by $`\mathstrut \mathcal E_k`$, its output by $`\mathstrut E_k`$ and the surviving output by $`\mathstrut B_k`$. Their dimensions are

```math
s_k=\binom nk d^k,\qquad m_k=d^{n-k}
```

respectively, using the explicit Kraus representation. Let $`\mathstrut \tau=I_D/D`$ and $`\mathstrut \tau_R=I_K/K`$. Send half a normalized Bell state of rank $`\mathstrut K`$, retaining reference $`\mathstrut R`$. Write $`\rho_{RE_k}(U)`$ for the reduced state after the fixed-count channel. We bound the trace norm of

```math
Z_k(U)=\rho_{RE_k}(U)-\tau_R\otimes\mathcal E_k(\tau).
```

### A second moment with the rank charged

For message indices $`\mathstrut i,j`$ let

```math
X_{ij}=|i\rangle\langle j|\otimes I_r/r-\delta_{ij}\tau,
```

where the first term is padded with zeros on the unused input space. Tracing out $`\mathstrut T`$ gives precisely the factor $`\mathstrut I_r/r`$. Each $`\mathstrut X_{ij}`$ is traceless and has squared Hilbert–Schmidt norm $`1/r-\delta_{ij}/D`$. The $`\mathstrut i,j`$ block of $`\mathstrut Z_k`$ is $`\mathcal E_k(UX_{ij}U^\dagger)/K`$.

Let $`\mathstrut F_A`$ and $`\mathstrut F_E`$ swap two copies of the input and environment, respectively. For any traceless $`\mathstrut X`$ and $`Y=UXU^\dagger`$, the two-copy Haar identity gives

```math
\mathbb E_U[Y\otimes Y^\dagger]
=\frac{\|X\|_2^2}{D^2-1}(F_A-I/D).
```

Indeed the average lies in the span of the identity and swap by unitary invariance on two copies. Its trace is zero and its contraction with the swap is $`\|X\|_2^2`$, fixing both coefficients. Contract after applying two copies of $`\mathstrut \mathcal E_k`$. The identity term is subtracted and has nonnegative contraction. For the swap term,

```math
\begin{aligned}
\mathrm{Tr}\big[\mathcal E_k^{\otimes2}(F_A)F_E\big]
&=D^2\mathrm{Tr}\big[J(\mathcal E_k)^2\big]\\
&=D^2/m_k .
\end{aligned}
```

The first equality follows by expanding the input swap in matrix units, with $`\mathstrut J`$ normalized to trace one. For the second, the complementary Choi state shares its nonzero spectrum with the survivor output for input $`\mathstrut \tau`$, which is $`\mathstrut I_{m_k}/m_k`$ for every deletion pattern. Thus

```math
\mathbb E_U\|Z_k\|_2^2
\le\frac{D^2}{D^2-1}\frac{1}{r m_k}.
```

Here the squared norms of all $`K^2`$ blocks add. By Cauchy–Schwarz on the $`K s_k`$ output dimensions and then on the average,

```math
\mathbb E_U\|Z_k\|_1
\le \left[\frac{D^2}{D^2-1}\frac{K}{r}
\binom nk d^{2k-n}\right]^{1/2} .
```

### Recovery and choice of rates

For fixed $`\mathstrut U,k`$, the actual state on $`\mathstrut R E_k B_k T`$ is pure. A purification of the product comparison state contains a perfect Bell pair between $`\mathstrut R`$ and the decoded message. Uhlmann's theorem gives a receiver isometry on $`\mathstrut B_k T`$ into the decoded message and sufficiently large local workspace, followed by discarding the workspace. Its Bell infidelity is at most $`\|Z_k\|_1`$, by the trace-distance bound on root fidelity and $`1-x^2\le2(1-x)`$ for $`0\le x\le1`$.

Choose $`u=\min\{e,b\}`$ and any positive rate $`R_0\lt A+u`$. Take

```math
K=\lfloor 2^{nR_0}\rfloor,\qquad
r=2^{\lfloor nu\rfloor}.
```

These choices respect both the shared-rank budget and $`Kr\le D`$, since $`A+2u\le A+2b=a`$. For $`x=k/n`$, the exponential rate of the quantity under the square root is bounded by

```math
R_0-u+h_2(x)+(2x-1)a+O(1/n).
```

This uses $`\binom nk\le2^{nh_2(x)}`$. At $`x=p`$ the limiting expression is negative. By continuity it stays strictly negative on a fixed neighborhood of $`p`$. Outside it, bound the infidelity by one and use binomial concentration. Averaging first over the actual length probabilities and then over $`\mathstrut U`$ gives vanishing mean Bell infidelity. One encoder for each $`n`$ achieves at most this mean, with the decoder chosen only by final length. This argument neither chooses separate encoders by length nor supplies internal boundaries.

### From a Bell pair to every reference

A high Bell score alone need not control worst-case error at growing dimension. Restrict the code once, **after** averaging over lengths. Let $`\mathstrut W`$ be a Stinespring isometry of the entire decoded channel and let $`\mathstrut F_e`$ denote its squared Bell fidelity. There is a unit vector $`v`$ in the discarded system such that, with $`V|\psi\rangle=|\psi\rangle|v\rangle`$,

```math
K^{-1}\|W-V\|_2^2=2-2\sqrt{F_e}.
```

To see this, contract the purified Bell output against the target Bell vector. The resulting environment vector has norm $`\sqrt{F_e}`$. Take its unit direction, or any unit vector if the norm vanishes. The normalized trace overlap of the two isometries is then $`\sqrt{F_e}`$.

At least half of the eigenvalues of $`(W-V)^\dagger(W-V)`$ are at most twice their mean. Encode into the corresponding subspace and decode back from it, assigning a fixed fallback state to the orthogonal complement. On that subspace the operator norm of $`\mathstrut W-V`$ is at most $`2\sqrt{1-\sqrt{F_e}}`$. Tensoring an identity on any reference preserves this norm. The trace distance of the two pure outputs is bounded by their vector distance, and the final channel cannot increase it. Purifying any mixed input therefore yields the same bound on half-diamond error. Losing at most one logical qubit changes no asymptotic rate and uses no extra entanglement.

## A converse that charges the initial state

### From arbitrary codes to coherent information

Allow an arbitrary CPTP encoder and decoder. Test the code on a rank-$`\mathstrut K`$ Bell pair. Refine a mixed assistance state into its defining ensemble of pure states of Schmidt rank at most $`2^{ne}`$, and refine the encoder into Kraus operators. The decoded Bell score is an average over these outcomes, so one positive-weight normalized branch has at least that score. This is a witness for the upper bound only. The physical code must succeed without any postselection.

Before transmission that branch is pure on $`R A^n T`$, with the receiver's assistance register $`\mathstrut T`$ supported on dimension at most $`2^{ne}`$. Local receiver processing can be deferred to the decoder. The marginal of $`\mathstrut R`$ need no longer be maximally mixed. Let $`\mathstrut \rho`$ be the input marginal on $`A^n`$. For any channel $`\mathstrut \mathcal M`$ with output $`\mathstrut B'`$ and environment $`\mathstrut E'`$ define

```math
I_c(\rho,\mathcal M)=S(B')-S(E').
```

We may give the receiver extra information if its output can be processed back into the actual channel. Denote such an extension by $`\mathstrut \mathcal M`$. By data processing of coherent information through that processing and decoding, followed by purity and subadditivity,

```math
\begin{aligned}
I(R\rangle\widehat Q)
&\le I(R\rangle B'T)\\
&=S(B'T)-S(E')\\
&\le I_c(\rho,\mathcal M)+ne.
\end{aligned}
```

For clarity, $`I(R\rangle Y)=S(Y)-S(RY)`$. If the decoded branch has Bell infidelity at most $`\epsilon`$, its trace distance from the Bell pair is at most $`t=\sqrt{\epsilon}`$. For $`t\le1/2`$, entropy continuity on dimensions $`\mathstrut K`$ and $`K^2`$ gives

```math
I(R\rangle\widehat Q)
\ge(1-3t)\log_2 K-2h_2(t).
```

This follows by bounding the two entropies separately against their ideal values $`\log_2 K`$ and zero. Vanishing half-diamond error implies $`t\to0`$. We now bound the coherent information uniformly in $`\mathstrut \rho`$.

### Block counts only for the upper bound

Partition the input into blocks of length $`\mathstrut L`$ and one shorter final block if needed. Reveal each block's survivor length. Concatenating the outputs and forgetting the boundaries recovers the original channel, including correlations across blocks. This extension is the product of the independent block channels.

For a block of length $`\ell\le L`$, the probability of no deletion satisfies

```math
q_0=(1-p)^\ell\ge1-\ell p\ge1/2.
```

Write $`\mathstrut q_j`$ for its binomial count probabilities. The receiver output is a direct sum over $`\mathstrut j`$, with the input itself on branch zero. Copying the count into the environment in the Stinespring representation gives the same direct sum there, with a fixed pure state on branch zero and the corresponding fixed-count complementary channels otherwise. The positions **within** a count branch remain coherent in the environment.

This is a [degradable flagged channel](../references/RELATED_WORK.md#assistance-and-decoupling). From branch zero at the receiver, simulate the complementary channel for each $`\mathstrut j\ge1`$ with probability $`q_j/q_0`$. Their sum is at most one. On the residual probability and on every received nonzero branch, prepare the fixed branch-zero environment state. The resulting channel exactly reproduces the complement, including for entangled inputs.

Consequently coherent information on the product is at most the sum of the individual coherent informations on the input marginals. For two blocks the difference between that sum and the joint quantity is

```math
I(B'_1:B'_2)-I(E'_1:E'_2)\ge0
```

by local degradation and mutual information data processing. Iteration proves the claim for any number of blocks. This uses degradability of the extension only.

### Why a nonuniform input cannot evade the penalty

On one block let $`\omega`$ be its input, $`\tau_\ell=I/d^\ell`$, and put

```math
\delta=D(\omega\|\tau_\ell)=\ell a-S(\omega).
```

Here $`D(\cdot\|\cdot)`$ is quantum relative entropy in bits. On branch zero the coherent information is exactly $`\ell a-\delta`$. For $`\mathstrut j\ge1`$, let $`\mathstrut \sigma_j`$ and $`\mathstrut \xi_j`$ be the environment states of that branch on $`\mathstrut \tau_\ell`$ and $`\omega`$, respectively. The [uniform Choi bound](alignment-spectrum.md#3-counting-all-alignments-from-one-pattern) and equality of complementary spectra give

```math
\|\sigma_j\|_\infty\le
\frac{C_d^j}{d^j\binom \ell j}.
```

Relative entropy data processing gives $`D(\xi_j\|\sigma_j)\le\delta`$. The support inclusion holds since $`\mathstrut \tau_\ell`$ has full rank. Using the largest eigenvalue on that support,

```math
\begin{aligned}
S(\xi_j)
&=-\mathrm{Tr}(\xi_j\log_2\sigma_j)-D(\xi_j\|\sigma_j)\\
&\ge\log_2\binom \ell j+j(a-\log_2 C_d)-\delta.
\end{aligned}
```

The survivor entropy is at most $`(\ell-j)a`$. The count entropies in the two direct sums cancel, so the block coherent information is the weighted average of its branch values. The input deficit enters with coefficient $`-q_0+(1-q_0)\le0`$. This sign is why the block length matters. For a binomial count $`\mathstrut J`$,

```math
\mathbb E\log_2\binom \ell J=\ell h-H(J),
```

by conditioning the independent deletion pattern on its count. Combining the bounds gives

```math
I_c(\omega,\mathcal N_{\ell,p})
\le \ell(A+p\log_2 C_d)+H(J).
```

Sum over the full blocks. For fixed $`p`$, the shorter block contributes at most $`\mathstrut La`$, negligible after division by $`n`$ and passage to the long-code limit. Applying the Bell-score inequality gives $`Q_e\le A+e+\Delta`$. The independent [unrestricted converse](coding-theorems.md#capacity-sandwich) gives the other upper bound.

This is a vanishing-error converse for the budget-dependent rate. The [strong converse above the unrestricted bound](coding-theorems.md#strong-converse-above-the-explicit-upper-bound) remains separate. See the [resource interpretation](interpretation.md#the-value-of-a-shared-pair) for the operational consequences and [finite checks](../verification/README.md) for examples of the entropy and second-moment calculations.
