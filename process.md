# Joint growth fluctuations

Use the successive insertions at zero and the estimates in [intervals.md](intervals.md). All times below index completed insertions. Let $J_m=\sum_x u_m(x)$ be the cumulative jumps, and put
$$
     D_m(x)=\#\{\text{jumps right from }x\}
                       -\#\{\text{jumps left from }x\}
$$
through stage $m$. Let $P_m=\sum_{y\in S_m}y=\sum_x D_m(x)$ be the sum of the positions, and $c_m=(a_m+b_m)/2$. For sites $i$ and stage $m\le n$ put $t=m/n$, $x=i/n$, and
$$
 r_t=t/(2\rho),\qquad v_t(x)=\rho(r_t-|x|)_+^2,\qquad
 M_n(t,x)=n^{-3/2}\sum_{y\le i}D_m(y).
$$
Interpolate between grid points, bilinearly for two parameters. We use joint convergence in the uniform topology on bounded windows, including $0\le t\le1$. For the cumulative fields use a fixed compact space interval containing the limiting support of the increments in its interior, extending constantly on either side outside the random visited region.

## 1. Deterministic identities and leading estimates

Use (2) of [the interval proof](intervals.md) with $E_n=C n^\beta\log^3 n=o(\sqrt n)$. The following estimates hold simultaneously with probability tending to one:
$$
 \begin{split}
 b_m-a_m+1 &=m/\rho+O(E_n),\\
 P_m &=m c_m+ O((m+\log n)E_n).
 \end{split}                                                       \tag{6}
$$
Indeed, total mass is $m$, and the second estimate follows by summation by parts against $y-c_m$ on the visited interval, whose length is $O(m+\log n)$. In particular
$$
    \max_{1\le m\le n}|c_m-P_m/m|=O(E_n\log n)=o(\sqrt n).
$$

All the following martingales use chronological jumps with a nonanticipating legal schedule. A jump changes the sum of positions by a fair sign, and the sum of squared positions by one plus twice the departure position times that sign. Insertion at zero changes neither. Hence
$$
       \sum_{y\in S_m} y^2 = J_m + 2\sum_x x D_m(x).                \tag{7}
$$
For each large $l$ we have $\Pr(J_l>C l^3)\le C e^{-cl}$, with new constants as needed. Indeed the range is in $[-C_0l,C_0l]$ except at that cost by §1 of the interval proof. Stop also at the first exit from this region and at jump $\lceil C l^3\rceil$. On reaching that jump within the range before or at completion, at most $l$ particles have squared positions summing to at most $C_0^2 l^3$. For large $C$ the centered part of the squared-position martingale must have magnitude at least $C l^3/2$, with increments at most $2C_0l$. The bounded-increment bound gives the claim.

The ordered sequence of jump signs, extended if necessary, is i.i.d. fair, since we expose the direction only once a jump is selected. Thus uniformly in $m\le n$, $P_m=O_{\mathbb P}(n^{3/2})$. More precisely
$$
 \lim_{h\downarrow0}\limsup_n
      \Pr\left(\sup_{1\le m\le hn}|P_m|/(m\sqrt n)>\epsilon\right)=0. \tag{8}
$$
Group indices in $l/2<m\le l$ for dyadic $l\le2hn$. Above a fixed lower cutoff, except at total cost $\sum_l C e^{-cl}$ we have $J_l\le C l^3$. By the maximal second moment inequality for the signs the remaining probability for each group is at most $C_\epsilon l/n$. Sum, then send the lower cutoff to infinity, treating each fixed finite set directly. This proves (8) and the uniform bound $c_m=O_{\mathbb P}(\sqrt n)$.

For $i\ge0$, respectively $i\le0$, the following formulas hold:
$$
 \begin{split}
 u_m(i)&=2\sum_{y\in S_m,\,y>i}(y-i)
                     -2\sum_{y\ge i}D_m(y)+D_m(i),\\
 u_m(i)&=2\sum_{y\in S_m,\,y<i}(i-y)
                     +2\sum_{y\le i}D_m(y)-D_m(i).
 \end{split}                                                       \tag{9}
$$
Indeed twice the net rightward crossing of edge $(y,y+1)$ equals $u_m(y)-u_m(y+1)+D_m(y)+D_m(y+1)$. To the right of zero the net crossing equals the number of sleepers strictly beyond that edge. Sum and reflect. Both formulas agree at zero by the identity for $P_m$.

Uniformly for all half-lines and all completed $m\le n$, the sum of departure signs restricted to the half-line is $O_{\mathbb P}(n^{3/2}\sqrt{\log n})$. Use the maximal bounded-increment inequality through $Cn^3$ jumps and a union over the $O(n)$ relevant cuts on the range event. The deterministic sums with coefficient two in (9) are
$$
 \rho(b_m-i)_+^2+O(n E_n+n),\quad
 \rho(i-a_m)_+^2+O(n E_n+n)
$$
respectively by summation by parts and the lattice endpoint error. By (6), uniformly on the grid
$$
               \max_{m\le n,i}|u_m(i)/n^2-v_t(i/n)|
                           \ \longrightarrow\ 0                     \tag{10}
$$
in probability. In particular with probability tending to one no site makes more than $C n^2$ departures.

## 2. Space-time noise

Let $W$ be real Gaussian white noise with Lebesgue control on $\mathbb R\times\mathbb R_+$. Define
$$
 M(t,x)=\int_{\{y\le x,\,0<z\le v_t(y)\}} W(dy\,dz),\qquad
 B(t)=M(t,\infty).
$$
Then $M_n\Rightarrow M$, jointly with $n^{-3/2}P_m\Rightarrow B(t)$. In particular
$$
        \mathbb E[M(t,x)M(s,y)]
                    =\int_{-\infty}^{x\wedge y} v_{t\wedge s}(w)\,dw .
$$

Here is a proof using just deterministic portions of the independent arrow stacks for the limiting field. For a fixed finite collection of space-time points use the grid approximations. At time $m$ replace the used prefix of each stack by the deterministic prefix of length $\lfloor n^2 v_t(i/n)\rfloor$. For a given half-line the excess signs from used prefixes beyond those lengths are chronological martingale increments with predictable inclusion. Their number is $o_{\mathbb P}(n^3)$ by (10) and the range estimate. Stop after $\delta n^3$ such increments and apply the second moment bound, then let $\delta\downarrow0$. The deficit signs in unused suffixes up to the deterministic lengths are conditionally independent fair signs given the history at stage $m$, with number also $o_{\mathbb P}(n^3)$. Therefore both errors vanish after scaling. The deterministic-prefix fields converge jointly by the elementary triangular array central limit theorem. Overlap of prefixes gives the displayed covariance by Riemann summation.

For tightness in space **uniformly over time**, stop the whole evolution just before exceeding the cap $C n^2$ at any site, with $C$ fixed sufficiently large as in (10). For any spatial interval of $l$ sites the maximal fourth moment of its accumulated signs, divided by $n^6$, is at most $C'(l/n)^2$. Indeed at most $Cln^2$ signs are counted and each sign is fair conditionally on being selected. Use the maximal martingale inequality or integrate the maximal bounded-increment tail. Thus the fourth moment of spatial increments of $M_n$, measured in the sup norm in time, is bounded by $C'|x-y|^2$ on the grid, and the bound extends to the interpolation by splitting at grid lines. Dyadic chaining gives uniform spatial equicontinuity in probability. The cap changes the process with vanishing probability.

At a fixed spatial cut the signs drawn from its half-line in chronological order are i.i.d. fair if the list is extended by fresh signs at termination. The number drawn through stage $m$ divided by $n^3$ converges uniformly in probability to $\int_{-\infty}^x v_t(y)\,dy$ by (10). The usual invariance principle and continuity of this deterministic clock give tightness in time, since convergence of the clock to a deterministic limit needs no independence. One can first use step functions and then interpolate since the limiting paths are continuous. Use a finite spatial grid and the spatial equicontinuity to conclude joint tightness. This proves the claimed convergence, including the total via a cut beyond the range with high probability. The Gaussian field is taken in its continuous version.

## 3. Growth processes

Set $Z(t)=B(t)/t$ for $t>0$ and $Z(0)=0$. This process has a continuous version because $B$ has the law of Brownian motion at time $t^3/(12\rho^2)$. On the time grid we obtain
$$
    \left(\frac{a_m+m/(2\rho)}{\sqrt n},\
          \frac{b_m-m/(2\rho)}{\sqrt n}\right)
                             \ \Longrightarrow\ (Z(t),Z(t)).        \tag{11}
$$
This follows from (6), (8) and §2. In particular the interval moves at order $\sqrt n$ while its length fluctuates by $o_{\mathbb P}(\sqrt n)$ around $m/\rho$.

The odometer limit is
$$
 \frac{u_m(i)-n^2 v_t(x)}{n^{3/2}}\ \Longrightarrow\
 \begin{cases}
  2\rho(r_t-x)_+ Z(t)-2[B(t)-M(t,x)],&x\ge0,\\
 -2\rho(r_t+x)_+ Z(t)+2M(t,x),&x\le0 .
 \end{cases}                                                       \tag{12}
$$
Indeed (9) and the bounds after it have error $o_{\mathbb P}(n^{3/2})$ in the deterministic sums when using the actual endpoints. Expand their squared positive parts using (11). The quadratic remainders are $O_{\mathbb P}(n)$ uniformly as the derivative of the squared positive part is Lipschitz. Single-site sign terms disappear by spatial tightness in §2. The two expressions agree at zero since $2\rho r_t Z(t)=B(t)$. The convergence in (11)–(12) is joint.

Finally
$$
 \frac{J_m-n^3 t^3/(12\rho^2)}{n^{5/2}}
                    \ \Longrightarrow\ -2\int_{\mathbb R}\int_0^{v_t(y)}
                                                   y\,W(dy\,dz).    \tag{13}
$$
Sum (12) in space using the range estimate. The Riemann error in summing the leading profile is $O(n^2)$ and $\int v_t=t^3/(12\rho^2)$. The two endpoint-shift terms cancel in the integral by symmetry. Integrating the remaining terms gives (13) by mean-square Fubini, equivalently by summation by parts in (7). This is a Brownian motion at time $t^5/(120\rho^4)$ since $4\int y^2 v_t(y)\,dy=t^5/(120\rho^4)$. Its covariance with $B(s)$ vanishes for every $s,t$ by oddness of the integrand, giving independence of the full limiting work and displacement processes.
