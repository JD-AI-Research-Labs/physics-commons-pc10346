# Hyperuniform counts and joint growth fluctuations from an ARW point source

**A conditional solution and extensions for [Physics Commons PC-10346](https://openrsi.foundation/openrsi-physics/commons/p/PC-010346/).** We use the two recent manuscript inputs (M) and (H) below. All assertions depending on them should be read with this qualification.

Consider activated random walk on $\mathbb Z$ with symmetric jumps at rate one and sleep at rate $0<\lambda<\infty$ when alone. Arrivals wake sleepers. Start with $m$ active particles at zero. Equivalently, insert them successively at zero and stabilize between insertions. Let $\rho$ denote the critical density, $S_m$ the final occupied set, and $S_m(I)$ its count in an interval $I$.

## Answer to the count question

The terminal sets converge locally in law to the infinite wired law $\pi$. The assumed local limit in the question therefore exists. For $\beta<1/2$ as in (H),
$$
               \operatorname{Var}_{\pi} S([1,L])\le C L^{2\beta}.
$$
Even **before taking the point-source limit**, the same bound holds for every interval of length $L$ in $[-c_0m,c_0m]$ for a fixed $c_0>0$. We prove an exponential tail in units of $L^\beta$ there. This deduction uses the previously proposed wired fluctuation theorem. See [the interval proof, §§1–2](intervals.md).

## The moving boundary

The uniform central bound cannot extend to all deterministic observation windows at finite $m$. Let $a_m,b_m$ be the leftmost and rightmost visited sites and $J_m$ the total jumps through insertion $m$. For a standard Brownian motion $B$, define $Z(t)=B(t^3/(12\rho^2))/t$ for $t>0$, with $Z(0)=0$. On $t=m/n\in[0,1]$, with linear interpolation,
$$
 \left(\frac{a_m+m/(2\rho)}{\sqrt n},\
       \frac{b_m-m/(2\rho)}{\sqrt n},\
       \frac{J_m-n^3t^3/(12\rho^2)}{n^{5/2}}\right)
        \Longrightarrow
 \left(Z(t),Z(t),\widetilde B(t^5/(120\rho^4))\right)
$$
jointly in the uniform topology. Here $\widetilde B$ is an independent standard Brownian motion. The two edges have **the same** displacement at this scale. The full jump profile has an explicit joint space-time Gaussian limit in [equation (12)](process.md).

In particular for $L_n=\lfloor n/(2\rho)+z\sqrt n\rfloor$, $z\in\mathbb R$ fixed,
$$
       \frac{S_n([1,L_n])-n/2}{\sqrt n}
                   \Longrightarrow \rho\min(z,Z(1)).
$$
Indeed use [the uniform interval discrepancy (2)](intervals.md) on the portion up to the rightmost visit, together with the edge limit. The leftmost visit is negative with probability tending to one. The limit has positive variance, so the liminf of the variance of this count divided by $n$ is positive, by applying the lower semicontinuity bound to the squared difference of two independent copies. The moving edge thus changes the fluctuation scale.

## Inputs and proof guide

The following two inputs from [ARW-Critical](https://github.com/nitromannitol/ARW-Critical/tree/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a) are **AI-generated text, unverified**. We use the stated results, without a claim to have established them independently.

* **(M)** [Input and domain comparison, Theorem 1.1 and Corollary 1.2](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/results/02-wired-limit/monotonicity.tex). In finite killed domains the terminal set from an all-active input is stochastically increasing in the input and domain, on common sites. The wired laws converge locally to $\pi$. The wired law in a finite domain is obtained from one active per site and dominates every terminal law with all particles initially active. Indeed one can add enough particles to fill all sites and route the surplus out with company, leaving fresh stacks.
* **(H)** [Sublinear number variance, Theorem 1.1](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/results/03-hyperuniformity-in-one-dimension/hyperuniformity.tex). Uniformly for every interval of length $l$ in a finite wired host on the line, the count differs from $\rho l$ by more than $t l^\beta$ with probability at most $C e^{-ct}$ for $t\ge1$, for some $0<\beta<1/2$.

[Intervals](intervals.md) uses company moves for the central comparison, then a flux estimate and simultaneous tests on smaller intervals to control the entire random aggregate. [Growth](process.md) identifies both edge and work fluctuations from one Gaussian field of jump directions. The [research record](log.md) distinguishes the point-source results from earlier wired, density and sandpile results.

The argument is analytical. The optional [finite check](verify.py) uses the Python standard library. Run the following in this directory and compare with [check.txt](check.txt).

~~~sh
python3 -IB -W error verify.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
