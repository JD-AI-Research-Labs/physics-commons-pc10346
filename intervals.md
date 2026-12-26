# Counts throughout a growing aggregate

Use the notation and hypotheses (M) and (H) of [the overview](README.md). Insert particles successively at zero and stabilize between insertions, keeping the stacks. At stage $m$ let $S_m$ be the occupied set, $[a_m,b_m]$ the entire visited interval through this stage, and $u_m(x)$ the total number of departures from $x$. Count the source as visited, also setting $a_0=b_0=0$. These fields at each stage have the all-at-once law by the usual abelian property. We use $S_m(I)$ for the number of sleepers in $I$.

## 1. Range and stabilization

We record an elementary estimate. In a killed interval, for a prescribed set $D$ the probability of visiting every site of $D$ and leaving it vacant is at most $q^{|D|}$, where $q=1/(1+\lambda)$. This uses the [sleep suppression test of Titov, §§2–3](https://github.com/DTitovAI/physics-commons-research/blob/172ce5f5afd3f3fc5c4ebdc16266b08a4d0abbc6/pc-11499-sleeper-patterns/proof.md). Use uniform jump arrows and independent bits of probability $1-q$ for a nonempty gap of sleep instructions immediately before each arrow. With $j>0$ total particles supplied at a vertex including all inputs and arrivals, the number of departures is $j$ minus the bit at rank $j$. For zero supply it is zero. This nondecreasing response gives a least fixed point for the departure counts by iterating from zero. See also [Rolla, §2](https://arxiv.org/abs/1906.05037).

Suppress all sleeps in $D$. The resulting counts dominate the original ones. On the stated event the original counts already solve the modified equations, so the two fields agree. But the modified experiment did not inspect any bits in $D$. At each of the positive final supplies there, the bit at that rank must be zero, giving the bound. Only necessity is used.

Consequently, for some $\delta>0$, any particular interval $I$ is visited throughout and has fewer than $\delta |I|$ sleepers with probability at most $C e^{-c |I|}$. Sum the previous estimate over at most $\delta |I|$ exceptions, taking $\delta$ small enough that
$$
     -\delta\log\delta-(1-\delta)\log(1-\delta)
                  +(1-\delta)\log q<0.
$$
This bound holds on exhaustion for fixed $m$. In detail, visiting a site at distance $r>Cm$ entails visiting an entire segment of length $r$ with at most $m$ sleepers, hence costs at most $C e^{-cr}$ uniformly in the killing boundary. The events of reaching that site increase under exhaustion. Almost surely the ultimate range is finite, and the stabilization then agrees with a finite experiment with no exits. The all-visited interval estimate passes to this limit, and all $m$ initial particles are retained.

## 2. Interior windows and the limiting law

We first prove a bound without any logarithmic error in the central region. There are $c_0,c,C>0$ such that for any $I\subset[-c_0 m,c_0 m]$ of length $l\ge1$ and $t\ge1$,
$$
          \Pr(|S_m(I)-\rho l|>t l^\beta)\le C e^{-ct}.             \tag{1}
$$
The upper tail follows directly from (M) and (H) on exhaustion. For the lower tail first route only excess particles with company until each site holds at most one active. This parks successive independent walks at their first empty sites. The occupied interval contains $[-c_0m,c_0m]$ except at cost $Ce^{-cm}$. Indeed, if the left and right extents are $A,B$ respectively, the next walk extends right with probability $(A+1)/(A+B+2)$ by gambler's ruin. Once $m/2$ sites have been filled, if $B<c_0m$ this probability is at least $1/2$ for small $c_0$ and large $m$. Compare the remaining trials up to reaching the target with independent fair bits and use the same estimate on the left. This construction may be performed in a killed interval containing $[-m,m]$. The unused stacks are fresh.

Thus on this filling event the conditional final law on the central interval dominates its wired law by (M). Apply (H) and pass to exhaustion. The extra error $Ce^{-cm}$ is absorbed into (1) since for $t>l^{1-\beta}$ the event is impossible. In particular
$$
                  \operatorname{Var} S_m(I)\le C l^{2\beta}.
$$

The laws of $S_m$ converge locally to the infinite wired law $\pi$. Indeed they are stochastically bounded above by $\pi$, and the preceding filling argument bounds increasing local event probabilities from below by their wired probabilities on the increasing central intervals minus $Ce^{-cm}$. Apply (M). All finite occupation moments determine the finite-dimensional laws by inclusion-exclusion. This proves the claimed limit and its variance bound.

## 3. Uniform control all the way to the visited edges

For every fixed $A>0$, with probability at least $1-C_A n^{-A}$, simultaneously for $1\le m\le n$,
$$
  [a_m,b_m]\subseteq[-C_A m-C_A\log n,C_A m+C_A\log n],\qquad
  \max_{I\subseteq [a_m,b_m]}\big|S_m(I)-\rho |I|\big|
                          \le C_A n^\beta\log^3 n .                 \tag{2}
$$
The maximum is over integer intervals. We prove this for $n$ sufficiently large. Constants can change between estimates. Use §1 and a union bound to get the first inclusion and to ensure at least $\delta |I|$ sleepers on every visited interval of length at least $C_A\log n$. Use (M) and (H) for all upper bounds simultaneously. For the lower bounds we need to account for selection of the visited interval.

All relevant counts are bounded by $n^5$ outside an equally small exception. Indeed, in a killed host $[-C n,C n]$ beyond the asserted range the jumps of $m$ particles are bounded by the sum of at most $n$ independent walk exit times. These have uniformly bounded exponential moments at parameter $c/n^2$ by the exit-time formula and the Markov property. Use a union bound also over $m$. At each site let $R_x,L_x$ be right and left jumps through stage $m$. With the same high probability
$$
               |R_x-L_x|\le C_A\sqrt{u_m(x)\log n}                  \tag{3}
$$
simultaneously. Use the independent arrow bound at every site and every deterministic rank through $n^5$.

**High departure counts.** If $x\ge0$ and $b_m-x\ge r\ge C_A\log n$, then
$$
                          u_m(x)\ge c_A r^2/\log n .                \tag{4}
$$
We can take integer $r$. For $x\le i\le x+\lfloor r/2\rfloor$ mass balance gives
$$
                    R_i-L_{i+1}=S_m([i+1,b_m])\ge\delta r/2.
$$
If $L_i\le h=c' r^2/\log n$, then by (3), $u_m(i)\le 4h+C_A'\log n$. Thus $|R_i-L_i|\le\delta r/4$ on choosing $c'$ small and $r/\log n$ sufficiently large. It follows that $L_{i+1}\le L_i-\delta r/4$. Starting with $L_x\le h$ this would force negative counts within the indicated segment. This proves (4), with the reflected assertion on the left.

**A simultaneous test.** Let $D$ be an arbitrary interval of length $l$ in the host, with at most $n$ starts at zero and a given number at each endpoint as imports, up to $n^5$ per end. For the true imports, advancing these to the beginning and killing exits reproduces the final counts in $D$ and all its jump counts. See [Titov, PC-12565, §3](https://github.com/DTitovAI/physics-commons-research/blob/219e8789097c680c7486a68595d8ae4db3a7df1e/pc-12565-linear-budget/proof.md). There are only polynomially many such tests over all these choices.

For each fixed test, first route excess particles with company, as in §2 but with killing. If there are no remaining holes, the fresh final count has the wired law and (H) applies. If there is a hole, no first-stage jump was made there. In the remaining stage each site's jump count is bounded in law by the sum of the visits of at most $l$ independent walks to that site before exit. A single such visit count has a geometric upper tail with parameter at least $c/l$ by gambler's ruin. Thus the probability of exceeding $C_A l^2\log n$ visits in total is at most $\exp(C l-c C_A l\log n)$. The estimate holds conditionally on the first-stage record, including the choice of a particular hole. By a union bound and abelianness we have simultaneously
$$
     \min_{x\in D}u_m(x)> C_A l^2\log n
        \ \Longrightarrow\ S_m(D)\ge \rho l-C_A l^\beta\log n       \tag{5}
$$
for the actual interval restrictions, outside an event of probability at most $C_A n^{-A}$. The conditional arguments concerned fixed import vectors only.

Split each side of the visited interval into distance bands $r\le\operatorname{dist}(x,\text{outer endpoint})<2r$ for dyadic $r$, assigning zero to one side. Omit the $O_A(\log n)$ sites nearest each edge. In every remaining band, after intersecting with $I$, split into pieces of length at most $\lfloor c''_A r/\log n\rfloor$. Increase the cutoff on omitted sites and choose $c''_A>0$ sufficiently small so that (4) implies the premise of (5). There are $O_A(\log n)$ pieces per band and $O(\log n)$ bands. Sum (5) over these pieces and pay for the omitted edges by their lengths. This proves (2).
