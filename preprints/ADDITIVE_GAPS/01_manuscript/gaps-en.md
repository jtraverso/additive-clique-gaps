# Additive Gaps for Clique Partitions and Covers

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
<jtraverso@gmail.com> · <https://orcid.org/0009-0003-6068-4096>  
Preprint 1.0 · December 28, 2026  
DOI <https://doi.org/10.5281/zenodo.25716370>  
Repository <https://github.com/jtraverso/additive-clique-gaps>

## Abstract

A fractional clique partition assigns nonnegative weights to cliques so that every edge has total weight one. Balogh, He, Krueger, Nguyen, and Wigal proved that the saving over an integral partition is $o(n^2)$ uniformly in the graph. We give an explicit rate. Let $T_0=1$, $T_{i+1}=2^{T_i}$, $L=\log_2^*n$, and $z=\ln(L+2)$. For $n\ge2$ the saving is at most $(3z/4+(\ln z)/4+45/8)n^2/L$. On a minimal violation of a dual constraint, a random cut that keeps matched pairs together bounds the total absolute deviation of the edge prices from one. We also give a rate for costs depending on clique order. For covers, where repeated use is allowed, we disprove a conjecture of the same authors. For each fixed $t\ge2$ and every positive multiple $n$ of $5t$, we construct a graph whose gap for covering $t$-cliques is $n^t/(10t^t)$ and whose gap for exact decomposition is zero.

**Keywords.** Clique covers, edge-clique partitions, fractional packings, graph removal.

**2020 Mathematics Subject Classification.** Primary 05C70. Secondary 05C35, 90C05.

## 1. The cost of rounding a clique partition

An edge-clique partition of a finite simple graph $G$ assigns each edge to exactly one clique. We write $\operatorname{cp}(G)$ for the minimum number of cliques in such a partition. Its fractional counterpart $\operatorname{cp}^*(G)$ minimizes $\sum_Q x_Q$ over nonnegative weights on cliques of order at least two, subject to

$$
\sum_{Q:\,e\in E(Q)}x_Q=1\qquad(e\in E(G)).
$$

Erdős Problem 81 concerns the maximum clique partition number of a chordal graph. Our work on that problem led us to ask how much fractional weights can save on the same graph. In [11] we constructed connected split graphs with additive gap $n^{2-o(1)}$. For general graphs, Balogh, He, Krueger, Nguyen, and Wigal [1, Theorem 1.10] proved that the gap is $o(n^2)$ uniformly over all graphs of order $n$. We give an explicit bound for every order starting at two. The rate depends on the number of times one must take a binary logarithm to reach one or less.

Let $T_0=1$, $T_{i+1}=2^{T_i}$, and $L=\log_2^*n=\min\{i:n\le T_i\}$. Write $z=\ln(L+2)$. All logarithms without a base are natural.

**Theorem 1.1.** Every graph $G$ on $n\ge2$ vertices satisfies

$$
0\le\operatorname{cp}(G)-\operatorname{cp}^*(G)
\le\left(\frac34 z+\frac14\ln z+\frac{45}{8}\right)\frac{n^2}{L}. \tag{1}
$$

For small $n$ the elementary bound on the partition number can be stronger than (1). The point of the estimate is that the coefficient of $n^2$ tends to zero at an explicit rate, uniformly over all graphs. The right side of (1) first falls below $n^2/4$ at $L=35$ (Appendix B.1).

The split graphs in [11] rule out any bound of order $n^{2-\epsilon}$ for fixed $\epsilon>0$. There is also an obstruction to rounding an optimal fractional solution by retaining only cliques in its support. That restriction can cost a quadratic number of additional pieces [12]. We allow the integral partition to use any clique of $G$.

The coefficient of $z$ in (1) comes from the distribution of edge prices in a dual linear program. We round these prices to a grid and regard each grid value as a color. A clique whose rounded prices fall short of its required saving must be repaired. It suffices to meet the inclusion-minimal such cliques. In a large minimal violation of order $h$, the sum of the absolute deviations of the prices from one is at most $7h$, although the clique has $\binom h2$ edges. Numbering the colors outward from one lets us use this estimate in the entropy argument.

Sections 3–6 give the proof for $L>2^{18}$. For $2^{12}<L\le2^{18}$ a direct estimate of the mean price suffices, provided we account for the integer cutoff more carefully (Appendix A). For $L\le4096$ we separate the cutoff from the rounding precision (Appendix B).

### 1.1. Costs depending on clique order

Suppose a clique of order $j$ costs $c_j$. We write $\operatorname{cp}_c$ and $\operatorname{cp}_c^*$ for the resulting integral and fractional minima. Put $r_j=\binom j2$.

**Theorem 1.2.** Let $G$ have $n\ge2$ vertices and $m$ edges. Suppose $c_2=1$ and $0\le c_j\le j-1$ for $3\le j\le n$. With $k=\max\{2,\lfloor\sqrt{L/(5z/4+23/20)}\rfloor\}$, we have

$$
0\le\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le m\min_{2\le j\le k}\frac{c_j}{r_j}+\frac{7n^2}{10L}. \tag{2}
$$

For edge partitions, [1, Theorem 1.10] assumes $c_j\ge1$ and $c_{j+1}-c_j\le c_2$ for $j\ge2$. Dividing by $c_2$ gives $\widehat c_2=1$ and $\widehat c_j\le1+(j-2)=j-1$ by summation. Although some normalized costs may fall below one, they are nonnegative. Thus (2) applies to the entire class after normalization. Multiplying by $c_2$ recovers the bound in the original units, since both minima scale by the same factor. Theorem 1.2 also permits zero costs and jumps larger than one in the normalized sequence.

The maximum with two keeps the minimum in (2) nonempty. When $k=2$, the partition into single edges already gives (2). Taking $j=k$ and letting $n$ grow gives, uniformly over the stated cost class,

$$
\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le \frac{2m}{k}+\frac{7n^2}{10L}
=O\!\left(n^2\sqrt{\frac{\ln L}{L}}\right),
$$

since $c_k/r_k\le 2/k$ and $k$ has order $\sqrt{L/\ln L}$. For unit costs the prices have a common center, which allows the larger cutoff used in (1).

### 1.2. What changes for covers

We now cover all $t$-cliques of $G$ by cliques of order at least $t$. Allowing smaller cliques, as in [1], gives the same minimum because they contain no target. If each $t$-clique must occur exactly once, we call the family a decomposition. Following Balogh, He, Krueger, Nguyen, and Wigal [1], we write $\mathrm{CC}_t(G)$ and $\mathrm{CD}_t(G)$ for the respective minimum sizes. In the fractional problems a clique $Q$ receives a weight $x_Q\ge0$, and the cost is $\sum_Q x_Q$. For each $t$-clique $A$ the two constraints are

$$
\sum_{Q\supseteq A} x_Q\ge1
\quad\text{for a cover},\qquad
\sum_{Q\supseteq A} x_Q=1
\quad\text{for a decomposition}.
$$

A superscript $*$ denotes the fractional minimum. In particular, $\mathrm{CD}_2=\operatorname{cp}$. For each fixed $t\ge2$, [1, Theorem 1.10] gives $\mathrm{CD}_t(G)-\mathrm{CD}_t^*(G)=o(n^t)$ uniformly in $G$. For covers, the same authors constructed graphs with gap at least $n^{2-o(1)}$ [1, Theorem 5.5] and conjectured that the gap is always $o(n^t)$ [1, Conjecture 5.2]. We obtain a gap of order $n^t$ even when the largest clique has order $t+1$. This order is best possible, since taking each target separately gives $\mathrm{CC}_t(G)\le\binom nt$.

**Theorem 1.3.** For integers $t\ge2$ and $b\ge1$, put $q=5b$ and $n=tq$. There is a connected graph $G$ of order $n$ and clique number $t+1$ for which

$$
\begin{aligned}
\mathrm{CC}_t(G)&=3bq^{t-1},&
\mathrm{CC}_t^*(G)&=\tfrac52 bq^{t-1},\\
\mathrm{CD}_t(G)&=\mathrm{CD}_t^*(G)=5b(q-1)q^{t-2}.
\end{aligned}
$$

In particular, the cover gap is $n^t/(10t^t)$. For $t=2$ it is $n^2/40$. Adding fewer than $5t$ isolated vertices gives the same leading term for every sufficiently large order, since no isolated vertex lies in a $t$-clique. This disproves Conjecture 5.2 of [1] for each fixed $t\ge2$.

Zhang [13, Theorem 1.6] proved that for fixed $t$ and sufficiently large $n$, the balanced complete $t$-partite graph maximizes $\mathrm{CC}_t$ among graphs of order $n$. When $n=tq$, its $q^t$ targets must be covered separately. In Theorem 1.3 the integral cover costs only $3q^t/5$. The gap arises because the fractional cover of the same graph costs $q^t/2$.

## 2. Five targets at a time

**Proof of Theorem 1.3.** Take $b$ disjoint cycles of length five and $t-1$ independent sets $V_1,\ldots,V_{t-1}$ of size $q$. Join every two distinct sets $V_i,V_j$ completely and join every cycle vertex to every $V_i$. There are no edges between distinct cycles. Since every cycle vertex is adjacent to every vertex outside the cycles and both sides are nonempty, the graph is connected. A largest clique consists of a cycle edge and one vertex from each $V_i$.

Call a choice of one vertex from each $V_i$ a transversal. Every $t$-clique has one of two forms. It consists of a transversal and one cycle vertex, or it consists of a cycle edge and one vertex from every outside set except one.

Fix a transversal $U$ and a cycle $C$. The five sets $U\cup\{v\}$ with $v\in C$ must all be covered. Any clique meeting this requirement for one of the five sets contains $U$ and meets $C$. It covers at most two of the five and cannot help with the five sets of another pair $(U,C)$. Thus each pair needs at least three cliques, or at least $5/2$ units of fractional weight. There are $bq^{t-1}$ pairs.

Weight $1/2$ on every $(t+1)$-clique attains the fractional bound. A target of the first kind has two extensions, one along each incident cycle edge. A target of the second kind has $q$ extensions and receives weight $q/2$.

For the integral cover, number the vertices of each cycle modulo five and write $e_i=\{i,i+1\}$. Label each $V_j$ by $0,\ldots,q-1$. According to the parity of the sum of the labels in $U$, we extend $U$ by the three edges of one of the following two families.

$$
\mathcal E_0=\{e_0,e_2,e_4\},\qquad
\mathcal E_1=\{e_0,e_1,e_3\}. \tag{3}
$$

Each family meets all five vertices. Their union contains every cycle edge. For a target of the second kind we may vary the label in the missing set, so both parities occur. This proves the two cover formulas.

![The solid edges in each choice in (3) cover the five cycle vertices. Varying the missing coordinate makes both choices available.](cycle.png)

For exact decompositions, let $M$ denote the total weight on $(t+1)$-cliques. Each uses $t-1$ targets of the second kind. There are $5b(t-1)q^{t-2}$ such targets, so $M\le5bq^{t-2}$. Every unit of weight on a $(t+1)$-clique saves $t$ units over taking its $t+1$ targets separately. Counting both kinds of targets, we obtain the following lower bound on the cost of any fractional decomposition.

$$
5bq^{t-1}+5b(t-1)q^{t-2}-t\cdot5bq^{t-2}
=5b(q-1)q^{t-2}.
$$

To attain the bound on $M$, we now use the sum of the outside labels modulo $q$. We include $U\cup e_i$ precisely when the sum is $i$ modulo $q$, for $0\le i<5$, in every cycle. The five residues are distinct since $q=5b\ge5$. A prescribed cycle edge and all but one outside label determine the remaining label uniquely. Thus each target of the second kind occurs once. For a fixed transversal and cycle at most one edge qualifies, so a target of the first kind occurs at most once. There is one qualifying transversal for each choice of a cycle edge and the first $t-2$ labels, giving $5bq^{t-2}$ cliques of order $t+1$. Taking the remaining targets separately attains the fractional lower bound. $\square$

For $t=2$, one cycle edge may be used with many outside vertices in a cover. In a partition its first use exhausts its capacity. The example following Conjecture 5.2 in [1] already shows that deleting a single edge can substantially change the fractional cover number. Here repeated use lets the difference between three and five halves accumulate over all pairs $(U,C)$.

## 3. The cost of limiting triple loads

### 3.1. The choice of a cutoff

We return to edge partitions. We first bound the cost of limiting the clique orders and then restrict the weight on each triple so that we can round the resulting packing in Section 5.

A clique of order $h$ saves $s_h=r_h-c_h$ over its constituent edges, with $s_2=0$ and $0\le s_h\le r_h$. For a clique $Q$ we write $E(Q)$ for its edges. Let $P$ be the maximum of

$$
\sum_Q s_{|Q|} x_Q,\qquad
x_Q\ge0,\qquad \sum_{Q:\,e\in E(Q)}x_Q\le1\quad(e\in E(G)), \tag{4}
$$

where $3\le |Q|\le k$. Let $P_{\mathrm{int}}$ be the integral maximum. Any unused capacity on an edge can be filled with that edge alone. In particular, $\operatorname{cp}_c(G)\le m-P_{\mathrm{int}}$.

If $Q$ has order $h>k$, we may replace one unit of its weight by weight $1/\binom{h-2}{j-2}$ on each of its $j$-subsets, for any $2\le j\le k$. Every edge of $Q$ retains load one. The replacement costs

$$
c_j\frac{\binom hj}{\binom{h-2}{j-2}}=r_h\frac{c_j}{r_j}.
$$

Since costs are nonnegative and $\sum_Q r_{|Q|}x_Q=m$, replacing all cliques larger than $k$ in an optimum increases its cost by at most $mc_j/r_j$. The resulting fractional partition has cost at least $m-P$, since its cliques of order at least three give a feasible packing in (4). Thus $m-P\le\operatorname{cp}_c^*(G)+mc_j/r_j$. Combining this with the integral bound and minimizing over $j$ gives

$$
\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le m\min_{2\le j\le k}\frac{c_j}{r_j}+P-P_{\mathrm{int}}. \tag{5}
$$

### 3.2. A price for each triple

Write $R=r_k$. For $\lambda>0$ let $P_\lambda$ be the maximum in (4) with the additional inequalities

$$
\sum_{Q\supseteq A}x_Q\le\lambda
\qquad (A\subseteq V(G),\ |A|=3). \tag{6}
$$

Any two distinct edges have at least three endpoints between them. Choosing three of these endpoints shows that the total weight of the cliques containing both edges is at most $\lambda$. This is the only extra condition the rounding argument will need.

The dual of the restricted problem has nonnegative edge prices $y_e$ and triple prices $u_A$. By finite linear programming duality we can choose them so that

$$
\sum_e y_e+\lambda\sum_A u_A=P_\lambda\le m,\qquad
\sum_{e\in E(Q)}y_e+\sum_{A\in\binom Q3}u_A\ge s_{|Q|}. \tag{7}
$$

The upper bound follows by setting every edge price to one and every triple price to zero. Our aim is to dispense with the triple prices at a small cost. We use two cuts for this purpose. In the first we separate the endpoints of a prescribed edge. In the second we keep together the endpoints of each edge of a matching.

### 3.3. Repairing the edge prices

We use a cap $C=4$ for unit costs and $C=2k$ for general costs. Given a mesh $\eta>0$, let $i_e=\lceil\min(C,y_e)/\eta\rceil$. To test a clique we use the prices

$$
p_e=\begin{cases}
i_e\eta & \text{if }i_e\eta<C,\\
i_e\eta+R & \text{if }i_e\eta\ge C .
\end{cases} \tag{8}
$$

The extra $R$ exempts every clique containing an edge in the last color from the test, since $s_h\le R$. We call a clique $Q$ of order $3\le h\le k$ deficient if $\sum_{e\in E(Q)}p_e<s_h-\eta$.

**Lemma 3.1.** For each $h$ there are at most $n^{h-3}m/(\lambda\eta)$ deficient cliques of order $h$. If a set $J$ of at most $\beta n^2$ edges meets every deficient clique, then

$$
P-P_\lambda\le 2\eta m+C\beta n^2. \tag{9}
$$

**Proof.** If $i_e\eta\ge C$, then $p_e\ge R\ge s_h$. Thus every edge of a deficient clique satisfies $y_e<C$ and $p_e=i_e\eta\ge y_e$. Now (7) gives total triple price greater than $\eta$. Each triple occurs in at most $n^{h-3}$ cliques of order $h$. Summing over triples and using $\lambda\sum_A u_A\le m$ proves the count.

Set $w_e=C$ on $J$ and $w_e=\min(C,y_e+2\eta)$ elsewhere. We claim that every clique of order $h\le k$, starting at $h=2$, has new price at least $s_h$. The base case follows from $s_2=0$. If all new prices on $Q$ are below $C$, then $Q$ misses $J$ and $y_e+2\eta<C$ on each edge. Hence $i_e\eta\le y_e+\eta<C$, so $w_e\ge p_e+\eta$. The clique passes the test because it misses $J$, and the increase covers the possible shortfall of $\eta$.

Suppose some edge $uv$ has new price $C$. For general costs, deleting $u$ leaves a clique of price at least $s_{h-1}$ by induction. The edge $uv$ pays for the difference, since

$$
s_h-s_{h-1}=h-1+c_{h-1}-c_h\le2h-3\le2k.
$$

For unit costs write $d_e=1-w_e$. We need $\sum_{e\in E(Q)}d_e\le1$. Place $u$ and $v$ on opposite sides of a cut and assign the other vertices independently to the two sides with equal probabilities. Each side is a proper subset of $Q$, so by induction the sum of the $d_e$ within either side is at most one. This also holds for a singleton. Every edge except $uv$ lies within a side with probability $1/2$. Taking expectations gives

$$
\frac12\sum_{e\in E(Q)\setminus\{uv\}}d_e\le 2.
$$

As $d_{uv}=1-4=-3$, the full sum is at most one. This proves the claim for both costs. The new prices are feasible for the dual of (4), and their sum is at most $\sum_e y_e+2\eta m+C|J|$. Equation (7) now gives (9). $\square$

### 3.4. A cut that preserves a matching

For unit costs the test on a clique of order $h$ compares its total price with $r_h-1-\eta$. The next lemma bounds the individual deviations from one even when deviations of opposite signs cancel in the test.

**Lemma 3.2.** Suppose $c_j=1$ for every $j$ and $0<\eta\le1/100$. If $Q$ is inclusion-minimal among the deficient cliques and $h=|Q|\ge100$, then

$$
\sum_{e\in E(Q)}|1-p_e|\le7h.
$$

**Proof.** Now let $d_e=1-p_e$ and let $d(W)$ be the sum on pairs of $W\subseteq Q$. We have $d(Q)>1+\eta$ and $d(W)\le1+\eta$ on every proper subset, the latter by nonnegativity of prices when $|W|\le2$. Each edge survives $h-2$ single-vertex deletions. Hence

$$
(h-2)d(Q)=\sum_{v\in Q}d(Q\setminus\{v\})\le h(1+\eta).
$$

It follows that $d(W)\le11/10$ for every $W\subseteq Q$, including $Q$ itself.

For a fixed matching $M$ on $Q$, we choose a side of a cut for each matched pair and for each unmatched vertex, independently and with equal probabilities. Both endpoints of a matched edge go to the chosen side. Each edge of $M$ stays within a side, and every other edge does so with probability $1/2$. The expected sum within the two sides is therefore

$$
\frac12\left(d(Q)+\sum_{e\in M}d_e\right)\le\frac{22}{10}.
$$

Keeping the matched pairs together thus gives an extra half of the matching sum in the expectation. Since $d(Q)>1$, this bounds the sum on any matching by $22/5-1<7/2$. It therefore suffices to partition the edges with positive deviation into $h$ matchings.

Label the vertices bijectively modulo $h$ and assign each edge with $d_e>0$ to the sum of its endpoint labels modulo $h$. Either endpoint and the sum determine the other endpoint, so each group is a matching. Summing over the $h$ residues gives

$$
\sum_{e\in E(Q)}|d_e|=2\sum_{d_e>0}d_e-d(Q)\le7h.
\qquad\square
$$

A uniform choice of an edge of $Q$ thus gives mean absolute deviation at most $14/(h-1)$. In Section 6 we use this estimate to number the colors of large deficient cliques. The next lemma explains why the mean of those numbers suffices.

## 4. Removing colored cliques of several orders

A color profile of a clique records the color on every pair of its vertices. We specify a family of forbidden profiles of orders from $3$ to $k$, closed under relabeling. A copy is a vertex set whose profile belongs to the family. A set of edges meets a copy if it contains one of its edges.

Our proof uses the cut approximation of Frieze and Kannan [7] and the entropy argument of Fox [6] in the form developed by Conlon and Fox [2, Lemmas 2.8 and 2.9]. We need to keep track of the dependence on $k$. In the proof of [2, Lemma 2.8] a union bound gives a lower bound on the sum of the exceptional masses over the edges of a copy. Conlon and Fox select one edge with large exceptional mass. We retain the sum when estimating the entropy increase.

**Lemma 4.1.** Let $k\ge3$ be the largest order allowed and put $R=\binom k2$. We use a scale $Q$, a loss parameter $\rho$, and an initial tower height $H_0$. The three choices are

$$
\begin{array}{c|ccc}
 &Q&\rho&H_0\\ \hline
 k\ge18&k&4k&10+3k\\
 k\ge18&k&16k&10+3k\\
 3\le k\le32&32&320&6
\end{array}
$$

Suppose $1\le F\le Q^5$ and $Q^{-5}\le\beta\le1$. The colors are numbered $0,\ldots,F-1$. Let $E$ be a real number satisfying $E\ge\ln(F/(2\beta))$. Alternatively, if the mean color number on every forbidden profile is at most $M>0$, it suffices to assume $E\ge1+\ln((1+M)/(2\beta))$.

Suppose $I$ is a positive integer such that

$$
R E<I(1-1/\rho)^3,\qquad H=H_0+I.
$$

If $n\ge T_H$ and the graph contains at most $n^h/T_H$ forbidden copies of each order $3\le h\le k$, then at most $\beta n^2$ edges suffice to meet every forbidden copy.

**Proof.** Assume that no such set exists. Fix a maximal family of $\nu$ edge-disjoint forbidden copies. Their union $G_0$ meets every forbidden copy by maximality. Thus, with $d=2|E(G_0)|/n^2$,

$$
\nu>(\beta/R) n^2,\qquad 2\beta<d\le 2R\nu/n^2. \tag{10}
$$

We retain all vertices and use only the edges of $G_0$ with their original colors. A forbidden copy in $G_0$ is still a forbidden copy in $G$ because its profile specifies an edge on every pair. We call the $\nu$ selected copies witnesses.

### 4.1. Refinement and its size

In all three cases $Q\ge18$, $k\le Q$, and $4\le\rho\le16Q$. We set

$$
\sigma=\frac{\beta}{R\rho},\quad
\alpha=Q^{-20},\quad \xi=Q^{-21Q^2},\quad x_0=Q^{42Q^2}.
$$

Here $\sigma n^2<\nu/\rho$. The three factors of $1-1/\rho$ in the proof will come from the number of witnesses retained, a product estimate on the remaining witnesses, and a convexity estimate on each color.

For a matrix $W$ on $A\times B$ we normalize the cut norm by $|A||B|$. Thus $\|W\|_\square$ is the largest absolute sum over a rectangle divided by the area of the full matrix. A cut norm bound also bounds the absolute average of $W(x,y)u(x)v(y)$ for $0\le u,v\le1$, by integration over level sets.

Given a partition $\mathcal P$ with $s$ parts, we refine it to $\mathcal Q$ so that on each pair of distinct old parts the indicator of each color differs from its new block averages by at most $2\xi$ in cut norm. We can do this with at most

$$
s\,2^{F(s-1)\lceil\xi^{-2}\rceil} \tag{11}
$$

parts. To see this, work first with a single indicator $W$ and a single pair of parts. Write $P$ for its current block averages. If a rectangle detects cut error greater than $\xi$, split each side by the corresponding subset and let $P'$ be the new averages. If $U$ is the detecting rectangle, then $\mathbb E[(W-P)\mathbf1_U]=\mathbb E[(P'-P)\mathbf1_U]$, since $U$ is a union of new blocks. Cauchy–Schwarz and the projection identity give

$$
\mathbb E[(P')^2]-\mathbb E[P^2]=\mathbb E[(P'-P)^2]>\xi^2.
$$

The mean square is at most one. Hence $\lceil\xi^{-2}\rceil$ binary splits suffice. Intersecting the partitions from all neighbors and colors gives (11). For a previous residual $g=W-P$, the common refinement has residual $g-\mathbb E(g\mid\mathcal Q)$, where conditioning uses the two refined vertex labels. Testing the conditional mean on a rectangle amounts to testing $g$ against the conditional means of the two indicators. Each lies in $[0,1]$, which explains the factor two.

Initially we partition the vertices into groups of $\lfloor\sigma n/8\rfloor$ vertices with a possibly shorter last group. We claim that after $i$ refinements the number of parts is at most $x_i$, where

$$
x_{i+1}=2^{x_i+x_i^3},\qquad x_i^4\le T_{H_0+i}.
$$

In the first two rows we have $x_0^4=k^{168k^2}\le2^{168k^3}\le T_{10+3k}$, since $168k^3\le 2^{8+3k}\le T_{9+3k}$. In the last row $x_0^4=2^{860160}\le 2^{2^{20}}\le T_6$. In every row $R\rho\le 8Q^3\le Q^4$, so $\sigma\ge Q^{-9}$ and $65/\sigma\le x_0\le n$. The initial groups thus have size at most $\sigma n/8$ and their number is at most $16/\sigma+1\le x_0$. In (11) both $F$ and $\lceil\xi^{-2}\rceil$ are at most $x_0$. Hence the next partition has at most $2^{x_i+x_i^3}$ parts, and $4(x_i+x_i^3)\le x_i^4$ proves the tower bound by induction.

For $i<I$ and $s\le x_i$, the estimate needed for counting copies is

$$
2\rho\alpha^{-R}(16s/\sigma)^k
\le x_i^{2k+1}\le 2^{x_i^4}\le T_H. \tag{12}
$$

The first inequality uses $2\rho\alpha^{-R}\le32Q^{20Q^2+1}\le x_0$ and $16/\sigma\le x_0$. The second follows from $2k+1\le x_i$ and $\log_2 x_i\le x_i$.

### 4.2. What a witness contributes

At the start of each round we set aside witnesses that use an edge inside one part, meet a part smaller than $\sigma n/(16s)$, or use an edge whose color has density below $\sigma/(16F)$ on its pair of parts. We reconsider all witnesses in the next round. The three exclusions account for at most

$$
\frac{\sigma n^2}{16},\qquad
\frac{\sigma n^2}{16},\qquad
\frac{\sigma n^2}{32}
$$

edges, respectively. For the first bound we sum the internal pairs using the initial size bound on each part. For the second we count all edges incident to small parts. For the third we sum over the $F$ colors and the unordered pairs of parts, whose total area is at most $n^2/2$. Since the witnesses share no edges, at least $(1-1/\rho)\nu$ survive.

Fix a remaining witness of order $h$ in parts $A_1,\ldots,A_h$. All these parts are distinct. Choose one vertex uniformly and independently from each part. The probability of reproducing its profile is at most

$$
\frac{n^h}{T_H\prod_i|A_i|}
\le \frac{(16s/\sigma)^k}{T_H}\le\frac{\alpha^R}{2\rho}.
$$

There is no factorial in this count. The part containing a vertex determines its position in the tuple.

This probability is the expected product of $r_h$ color indicators. Replacing one indicator by its refined density changes the expectation by at most $2\xi$. Indeed, once we fix the other $h-2$ vertices, the remaining factors separate into a function of each endpoint and a constant, all in $[0,1]$. After all replacements the expected product is at most $\alpha^R/(2\rho)+2R\xi\le\alpha^R/\rho$, since $4R\rho\xi\le\alpha^R$ by $R\le Q^2$ and $\rho\le16Q$.

For a pair of parts $A,B$ and a color $f$, let $b_{ABf}$ be the fraction of its area lying in refined rectangles of $f$-density below $\alpha$. If none of the sampled pairs lies in such a rectangle for its required color, the product is at least $\alpha^{r_h}\ge\alpha^R$. The union bound gives

$$
\sum_{i<j} b_{A_i A_j f_{ij}}\ge1-1/\rho, \tag{13}
$$

where $f_{ij}$ is the color of the witness edge. We need the sum in (13) because retaining just one pair could cost a factor $R$.

### 4.3. Summing over the edges

For parts $A,B$ let $p_{ABf}$ be the density of color $f$ on $A\times B$, counting both orientations of each edge. Diagonal entries at individual vertices are zero. Write $\phi(x)=x\ln x$, with $\phi(0)=0$, and set

$$
\Phi(\mathcal P)=\frac1{n^2}\sum_{A,B\in\mathcal P}|A||B|
                     \sum_{f=0}^{F-1}\phi(p_{ABf}).
$$

Let $d_f$ be the number of oriented edges of color $f$ in $G_0$ divided by $n^2$. The numbers $q_f=d_f/d$ form a probability distribution. Jensen's inequality applied separately to each color gives

$$
0\ge\Phi(\mathcal P)\ge\sum_f d_f\ln d_f
=d\left(\ln d-\mathcal H(q)\right),\qquad
\mathcal H(q)=-\sum_f q_f\ln q_f.
$$

The bound $\mathcal H(q)\le\ln F$ gives $\Phi(\mathcal P)\ge-dE$ in the first case of the lemma. For the second, each witness has mean color at most $M$. Their edges are disjoint, so $\sum_f f q_f\le M$ even if the witnesses have different orders. Comparing $q$ with the geometric distribution $g_f=(1+M)^{-1}(M/(1+M))^f$ gives

$$
\mathcal H(q)\le-\sum_f q_f\ln g_f
\le\ln(1+M)+M\ln(1+1/M)\le\ln(1+M)+1 .
$$

Indeed, $\sum_{q_f>0}q_f\ln(g_f/q_f)\le\sum_{q_f>0}(g_f-q_f)\le0$. As $d>2\beta$, the same lower bound $-dE$ follows.

Every cell has nonnegative gain under refinement. Consider a cell of density $p\ge\sigma/(16F)$. At a refined density $x$ the height above the tangent at $p$ is

$$
\phi(x)-\phi(p)-(1+\ln p)(x-p)=p(1-u+u\ln u),\qquad u=x/p.
$$

If $x<\alpha$, then $u\le16F\alpha/\sigma\le16Q^{-6}\le1/(4\rho^2)$ since $Q^4\ge18^4>64\cdot16^2$. Thus $u(1-\ln u)\le1/\rho$, using monotonicity on $[0,1]$ and $1+\ln(4\rho^2)\le4\rho$. At zero we use the continuous extension. Averaging cancels the linear term. The gain on this cell is at least $(1-1/\rho)p b_{ABf}$ before multiplication by its area.

Let $\mathcal W$ be the family of surviving witnesses. The number $p|A||B|$ counts the edges of color $f$ between these two distinct parts. Two surviving witnesses may use the same pair of parts and color, but they always use distinct edges. Counting the two orientations in $\Phi$ and applying (13) gives

$$
\Phi(\mathcal Q)-\Phi(\mathcal P)
  \ge \frac{2(1-1/\rho)}{n^2}\sum_{W\in\mathcal W}\sum_{i<j}b_{A_iA_j f_{ij}}
  \ge\frac{2(1-1/\rho)^3\nu}{n^2}\ge\frac{(1-1/\rho)^3d}{R}. \tag{14}
$$

After $I$ refinements the total increase would exceed $dE$, whereas $\Phi$ stays in $[-dE,0]$. This proves Lemma 4.1. $\square$

## 5. Rounding on the original edges

Kahn [9] studied weighted objectives for fractional matchings of bounded rank. Ehard, Glock, and Joos [3] obtained simultaneous control of many weights in uniform hypergraphs. In our application the rank grows with $n$. Henriksson [8, Lemma 3] gives a related quantitative matching estimate in a study of clique partitions above the bipartite threshold. We give the bound we use, keeping the error in terms of the number of original points.

**Lemma 5.1.** Let $\mathcal F$ be a finite indexed family of nonempty subsets of an $m$-point set, each of size at most $R$, where $R\ge1$. For $\lambda\ge0$, suppose $w_f\ge0$, $0\le s_f\le R$, and

$$
d_v=\sum_{f\ni v}w_f\le1,\qquad
c_{vx}=\sum_{f\ni v,x}w_f\le\lambda\quad(v\ne x).
$$

Let $S=\sum_f w_fs_f$. For $0<\delta\le1/R$ and a positive integer $N$, put $p=e^{-\delta}$ and $u=\lambda e^{\delta(R-1)N}$. Some pairwise disjoint subfamily has total score at least

$$
e^{-\delta R}(1-p^N)S-NmR\sqrt{2\delta R^2u}. \tag{15}
$$

**Proof.** A large set is more likely than a small one to lose a point in a random round. We adjust its surviving weight to compensate for this bias, as in the reweighting approach to hypergraph covering in [5, Section 4]. The adjustment can make a point load exceed one. We estimate how much weight we must remove to restore feasibility.

### 5.1. One round

Give each set $f$ a mark of intensity $w_f$ and each point $v$ a separate mark of intensity $1-d_v$. A mark of intensity $b$ is active with probability $1-e^{-\delta b}$, independently of the other marks. A set mark touches its members, and a point mark touches only its point. Let $M_v$ be the marks touching $v$, $M_f=\bigcup_{v\in f}M_v$, and $\mu$ the sum of intensities. Then

$$
\mu(M_v)=1,\quad \mu(M_v\cap M_x)=c_{vx}\quad(v\ne x),
\qquad 1\le h_f:=\mu(M_f)\le R.
$$

We accept $f$ when its mark is the only active one in $M_f$. Accepted sets are disjoint. Its activation is independent of the other marks in $M_f$, whose combined intensity is $h_f-w_f$. The probability of accepting $f$ is therefore $(1-e^{-\delta w_f})e^{-\delta(h_f-w_f)}\ge\delta e^{-\delta R}w_f$. Thus the score $Y$ accepted in this round satisfies $\mathbb E Y\ge\delta e^{-\delta R}S$.

All points touched by an active mark leave the process, even after a collision. We give $f$ provisional weight

$$
W_f=w_fe^{\delta(h_f-1)}\mathbf1_{\{f\text{ survives}\}}.
$$

Since $f$ survives with probability $e^{-\delta h_f}$, we have $\mathbb E W_f=pw_f$ for every size. No weight grows by more than a factor $e^{\delta(R-1)}$ per round. The repair below only reduces weights. Thus the current pair loads satisfy $c_{vx}\le u$ throughout the $N$ rounds.

### 5.2. The load at a surviving point

Fix $v$ and let $\mathcal A$ consist of the sets containing it. Write $D_v=\sum_{f\in\mathcal A}W_f$. The point survives with probability $p$. Conditional on its survival, $D_v$ has mean $d_v$. For $f,g\in\mathcal A$, let $I_{fg}=\mu(M_f\cap M_g)$. The two sets survive together with unconditional probability $e^{-\delta(h_f+h_g-I_{fg})}$. Dividing by $p$ and including the weight factors gives

$$
\operatorname{Var}(D_v\mid v\text{ survives})
=\sum_{f,g\in\mathcal A}w_fw_g
       \bigl(e^{\delta(I_{fg}-1)}-1\bigr). \tag{16}
$$

The subtracted unit of intensity is $\mu(M_v)$. For $x\in f\setminus\{v\}$, the intensity of $M_x\cap M_g$ is one if $x\in g$. Otherwise it is at most $\sum_{y\in g}c_{xy}\le Ru$. The union of these intersections covers the part of $M_f\cap M_g$ outside $M_v$. For each fixed $f$ this gives

$$
\sum_{g\in\mathcal A} w_g(I_{fg}-1)
\le\sum_{x\in f\setminus\{v\}}(c_{vx}+Ru d_v)
\le(R-1)(1+R)u\le R^2u.
$$

In particular, the estimate includes $g=f$. Since $0\le\delta(I_{fg}-1)\le1$, the inequality $e^x-1\le2x$ on this interval bounds (16) by $2\delta R^2u$. Conditional Cauchy–Schwarz, $d_v\le1$, and the zero load on a removed point imply

$$
\mathbb E(D_v-1)_+\le p\sqrt{2\delta R^2u}.
$$

### 5.3. Repair and iteration

Put $\theta_v=1-1/\max(1,D_v)$ and $w'_f=W_f(1-\sum_{v\in f}\theta_v)_+$. For each $v\in f$ we have $w'_f\le W_f/\max(1,D_v)$, so every repaired load is at most one. The total loss of score is bounded by

$$
\sum_f s_f(W_f-w'_f)
 \le R\sum_f W_f\sum_{v\in f}\theta_v
 = R\sum_v(D_v-1)_+ .
$$

For the new fractional score $S'$ we obtain $\mathbb E S'\ge pS-B_0$, where $B_0=mR\sqrt{2\delta R^2u}$. We may keep the original $m$ in all rounds. After $i$ rounds, the repair ensures $d_v\le1$ for each surviving point. The bound on weight growth in Section 5.1 gives $c_{vx}\le\lambda e^{\delta(R-1)i}$ for each surviving pair. Thus the same one-round estimate applies at the next step with the original upper bound $u$.

Let $a_j=e^{-\delta R}(1-p^j)$. Since $1-p\le\delta$, we have $a_{j+1}\le\delta e^{-\delta R}+pa_j$. Hence

$$
\mathbb E(Y+a_jS')\ge a_{j+1}S-B_0.
$$

Some realization attains at least this expectation. With $j+1$ rounds left we choose such a realization and apply the induction hypothesis to the surviving sets, which are disjoint from the accepted sets. Starting with $a_0=0$, induction gives $a_NS-NB_0$. $\square$

### 5.4. Application to cliques

In (6) the points are the $m$ edges and a set consists of the edges of a clique. The score $s_h$ is at most $r_h$, so $S=P_\lambda\le m$ for an optimum. We take

$$
\lambda=k^{-32}e^{-k^6},\qquad
\delta=k^{-6},\qquad N=k^{10}.
$$

Since $R\le k^2$, we have $u\le k^{-32}$ and $\sqrt{2\delta R^2u}\le k^{-16}$. The additive term in (15) is therefore at most $m/k^4$. Also $1-e^{-\delta R}\le k^{-4}$ and $p^N=e^{-k^4}\le k^{-4}$. It follows that

$$
P_\lambda-P_{\mathrm{int}}\le 3m/k^4. \tag{17}
$$

## 6. The choice of parameters

We first prove both estimates for $L>2^{18}$, using Lemma 4.1 with $\rho=4k$. Appendices A and B treat the ranges $2^{12}<L\le2^{18}$ and $1\le L\le 2^{12}$, respectively.

### 6.1. A common iteration count

For the unit and weighted bounds, respectively, we use

$$
D_1=\frac34z+\frac14\ln z+\frac{17}{4},\qquad
D_c=\frac54z+\frac{23}{20}.
$$

In each proof let $D$ be the indicated value and put

$$
k=\left\lfloor\sqrt{L/D}\right\rfloor,\quad
R=\binom k2,\quad E=2(D-1/8),\quad I=L-(13+3k).
$$

The choice of $D$ pays for the entropy in Lemma 4.1. A smaller value allows a larger cutoff in (5). We first check the estimates common to the two proofs.

We use $z>62/5$ and $L\ge128z^3$. For the first inequality, $z>18\ln2$ and $0.69<\ln2<0.70$. For the second, $(e^x-2)/x^3$ increases for $x\ge3$. At $x=\ln(2^{18}+2)<12.6$ its value exceeds $2^{18}/12.6^3>128$.

The estimate $\ln z\le\ln16+z/16-1$ gives $12\le D_1\le23z/20$, and $16\le D_c\le27z/20$. To allow for the floor in $k$, set $a=52/5$ for unit costs and $a=19/2$ for weighted costs. In either case

$$
D(a+1/10)^2\le128z,\qquad
\sqrt{L/D}\ge(a+1/10)z,\qquad k\ge az,
$$

where the last step uses $z/10>1$. In particular, $k\ge128$ and $D_1\le k/9$ for unit costs. In both cases $k\ge100$, $D\le k/6$, and

$$
Dk^2\le L\le D(k+1)^2\le k^3/2.
$$

In particular $I\ge Dk^2-4k$. The required strict inequality for the number of refinements follows from

$$
I(1-1/(4k))^3-RE
\ge (Dk^2-4k)(1-1/k)-(D-1/8)k(k-1)
=\frac{k(k-33)}8+4>0. \tag{18}
$$

The height in Lemma 4.1 is now $H=L-3$. Write $X=T_H$. For both meshes below we have $\eta\ge k^{-4}$, since $L\le k^3$. As $X\ge k^{42k^2}$ by Section 4.1 and $n>T_{L-1}=2^{2^X}$, we obtain

$$
X/(\lambda\eta)\le Xk^{36}e^{k^6}
\le X^2 4^X\le 2^{4X}\le 2^{2^X}<n .
$$

Consequently $Xm\le n^3\lambda\eta$. Lemma 3.1 gives at most $n^h/X$ deficient cliques of each order $h$. The same count suffices for any subfamily with a smaller height.

### 6.2. The unit-cost bound

**Proof of Theorem 1.1.** We take $D=D_1$, $C=4$, and

$$
\eta=\frac1{2L},\qquad\beta=\frac1{8L},\qquad j=\max\{100,\lfloor k/2\rfloor\}.
$$

We apply Lemma 4.1 twice, with budget $\beta/2$ and the same $I$ each time. For the small cliques we can afford a larger entropy bound because they have fewer edges. For the large ones Lemma 3.2 will control the mean color.

The original palette has $f=1+\lceil4/\eta\rceil=8L+1$ colors. The second labeling below has maximum $12L+1$, attained at index $8L$. Since $2L\le k^3$ and $k\le3j$, both palettes fit within $12L+2\le14L\le7k^3\le189j^3\le j^5$. Also $j\ge100$, so $\beta/2=1/(16L)\ge j^{-5}$ as required.

**Small cliques.** We forbid all deficient profiles of orders at most $j$, using the original color numbers. We need only $3E/2$ for this family, since

$$
\ln(f/\beta)\le 7\ln2+2z\le 3E/2 .
$$

The lower cutoff of 100 keeps Lemma 4.1 available even when $k<200$. Since $k\ge128$, we have $j\le4k/5$ and hence $r_j/R\le(j/k)^2\le16/25$. Using $RE<I$ from (18) and $j\ge100$, we get

$$
\frac32Er_j\le\frac{24}{25}ER<\frac{24}{25}I
\le I\left(1-\frac1{4j}\right)^3.
$$

The height $10+3j+I$ is at most $H$. We thus obtain a set $J_0$ of at most $\beta n^2/2$ edges meeting every small deficient clique.

**Large minimal cliques.** Price one corresponds to the grid index $2L$. Starting there, we number the colors by

$$
a_i=\begin{cases}
2(2L-i)&\text{if }i\le 2L,\\
2(i-2L)+1&\text{if }i>2L .
\end{cases}
$$

The parity distinguishes the two sides of the center, so the new label determines the old price. On every edge $a_{i_e}\le4L|1-p_e|+1$. The extra term in (8) only increases the right side for the last color.

Suppose $Q$ is a minimal deficient clique of order $h>j$. Since $h\ge100$, Lemma 3.2 gives

$$
\frac1{r_h}\sum_{e\in E(Q)}a_{i_e}
\le 1+\frac{28Lh}{r_h}
=1+\frac{56L}{h-1}\le\frac{127L}{k}=:M . \tag{19}
$$

Indeed, $h-1\ge k/2-1$ and $(127L-k)(k/2-1)\ge56Lk$ because $L\ge k$ and $k\ge128$.

For the second application we forbid every deficient profile of order at most $k$ with mean new label at most $M$. Both tests depend only on the profile. This larger family includes the cliques in (19) and still satisfies the count in Section 6.1. Its entropy bound follows from

$$
\begin{aligned}
1+\ln((1+M)/\beta)
&\le 1+10\ln 2+2z-\ln k\\
&\le 1+10\ln 2+\tfrac12\ln(3/2)+\tfrac32 z+\tfrac12\ln z
\le E .
\end{aligned}
$$

For the first line we used $1+127L/k\le128L/k$. For the second, $L+2\le D(k+1)^2+2\le(3/2)zk^2$ gives $2\ln k\ge z-\ln(3/2)-\ln z$. The last inequality uses $\ln2\le0.70$ and $\ln(3/2)\le1/2$, so the constant term is at most $33/4$. This is where centering the prices reduces the coefficient of $z$.

By (18), Lemma 4.1 supplies a second set $J_1$ of at most $\beta n^2/2$ edges. Any deficient clique contains a minimal one. If the latter has order at most $j$, it meets $J_0$, and otherwise it meets $J_1$ by (19). The two applications take place on the original graph, so we need only the larger of their heights.

**Total cost.** Applying (9) to $J_0\cup J_1$ and adding (17), we get

$$
P-P_{\mathrm{int}}\le 2\eta m+4\beta n^2+3m/k^4
\le\frac{101}{100}\frac{n^2}{L},
$$

using $2m\le n^2$, $2L\le k^3$, and $3/(4k)\le1/100$.

For unit costs the first term in (5) is $m/R$. The effect of rounding the cutoff down is bounded by

$$
\frac{L}{k(k-1)}
\le D\frac{(k+1)^2}{k(k-1)}
=D+\frac{D(3k+1)}{k(k-1)}
\le D+\frac{36}{100}
$$

by $D\le k/9$ and $k\ge128$. Thus $m/R\le(D+36/100)n^2/L$. The two surcharges add to $137/100\le11/8$, and $D_1+11/8=3z/4+(\ln z)/4+45/8$. This proves (1). $\square$

### 6.3. The weighted bound

**Proof of Theorem 1.2.** We use $D=D_c$, $C=2k$, $\eta=1/(3L)$, and $\beta=1/(6kL)$. Here $\beta k^5\ge1$ and the original palette has at most $6kL+2\le k^5$ colors. In a deficient clique of order $h$, (8) gives

$$
\eta\sum_{e\in E(Q)}i_e\le\sum_{e\in E(Q)}p_e<s_h\le r_h.
$$

Thus the mean original color is at most $3L$. Since $L\ge D_c k^2\ge16k^2$ by Section 6.1, the entropy bound for this single application of Lemma 4.1 is

$$
\begin{aligned}
1+\ln\frac{1+3L}{2\beta}
&\le1+\ln\left(\frac52(4k)(L+2)^2\right)\\
&\le 1+\ln(5/2)+\frac52 z\le E .
\end{aligned}
$$

All deficient cliques are therefore met by at most $\beta n^2$ edges. By (9) and (17),

$$
P-P_{\mathrm{int}}\le\frac{2m}{3L}+\frac{n^2}{3L}+\frac{3m}{k^4}
\le\left(\frac23+\frac{3}{2k}\right)\frac{n^2}{L}
\le\frac{7n^2}{10L}.
$$

Substitution in (5) proves (2). $\square$

The logarithmic factor in (1) comes from the entropy budget for removing deficient cliques. A removal lemma using $O(R)$ tower levels with the same price and repair costs would allow a cutoff of order $\sqrt L$ and give an error of order $n^2/L$. Even for split graphs it remains open whether $\operatorname{cp}(G)-\operatorname{cp}^*(G)=O(n^2/L)$. The lower bound in [11] is a positive constant times

$$
n^2(\ln n)^{-5/2}\exp\!\left[-2\sqrt{\ln(24/7)\ln n}\right].
$$

This rules out a fixed power saving, but the displayed expression is $o(n^2/L)$. For the maximum gap $\Gamma(n)$ over connected split graphs, [11, Section 7] asks whether $\Gamma(n)\le n^2\exp(-b\sqrt{\ln n})$ for some absolute $b>0$. Such an estimate would imply the proposed $O(n^2/L)$ bound on that class, since $L\le\ln n$ for large $n$.

## Appendix A. The range $2^{12}<L\le2^{18}$

We prove (1) and (2) for $2^{12}<L\le2^{18}$. In this range a minimal deficient clique can have fewer than 100 vertices even at the cutoff. We can dispense with the matching argument because the original price labels now give a sufficiently small entropy bound. The main expense is rounding the cutoff to an integer.

### A.1. The common budget

Write $D=z+31/20$ for unit costs and $D=5z/4+23/20$ for general costs. We take

$$
k=\left\lfloor\sqrt{L/D}+t\right\rfloor,\qquad
t=\begin{cases}
1/5&\text{for unit costs},\\
0&\text{for general costs}.
\end{cases}
$$

The shift by $1/5$ lets us take a larger integer in the unit case. We pay for it by increasing $\rho$ from $4k$ to $16k$ in Lemma 4.1. We keep the cutoff in (2) unchanged.

Here $8.28\le z\le12.61$, by $0.69<\ln 2<0.70$ and $\ln(1+x)\le x$ for $x\ge0$. The tangent bound

$$
z\le 8.4+(L+2)/4096-1
$$

gives $400(z+31/20)\le L$ and $324(5z/4+23/20)\le L$. Indeed, both inequalities hold at $L=4096$ after this substitution, and both left sides have slope less than one. Thus $k\ge20$ for unit costs and $k\ge18$ for general costs. In either case

$$
D(k-1/5)^2\le L\le D(k+1-t)^2,\qquad 9.8\le D\le17.
$$

We use $E=2D$ and $I=L-13-3k$. Since $(2/5)Dk>3k+13$, the lower bound on $L$ gives $I>Dk(k-4/5)$. Consequently

$$
I(1-1/(16k))^3
>Dk(k-4/5)(1-1/(5k))
>Dk(k-1)=RE.
$$

For all the meshes below, $15L\le k^4$. Indeed, $(k+1)^2\le(6/5)k^2$ and $15\cdot17\cdot6/5<18^2$. In the unit case $D\le15$ and $k\ge20$ give $20L\le k^4$ by the same calculation. In particular $\eta\ge k^{-4}$, so the argument in Section 6.1 with $H=L-3$ gives the required count of deficient cliques. The palette size and $1/\beta$ are at most $k^5$ in both cases.

### A.2. General costs

With $C=2k$, $\eta=1/(4L)$, and $\beta=1/(6kL)$, the mean label on a deficient clique is at most $4L$ by (8). Since $D\ge23/2$ and $t=0$, we have $(27k/8)^2\le L$. Thus

$$
\frac{1+4L}{2\beta}
\le\frac{32}{9}\frac{27k}{8}(L+2)^2,\qquad
1+\ln\frac{1+4L}{2\beta}
\le 1+\ln(32/9)+\frac52z\le2D.
$$

Here $\ln(32/9)\le1.3$ follows from $(413/400)^{40}>32/9$. Lemma 4.1 meets all deficient cliques at once. By (9), (17), and $15L\le k^4$, their total rounding cost is at most

$$
\frac{2m}{4L}+\frac{n^2}{3L}+\frac{3m}{k^4}
\le\left(\frac14+\frac13+\frac1{10}\right)\frac{n^2}{L}
\le\frac{7n^2}{10L}.
$$

Equation (5) gives (2).

### A.3. Unit costs

We use $C=4$, $\eta=1/(2L)$, and $\beta=1/(8L)$. The mean original label is at most $2L$. This time

$$
1+\ln\frac{1+2L}{2\beta}
\le1+3\ln2+2z\le2D.
$$

Again one application of Lemma 4.1 suffices. As $20L\le k^4$, the cost in (9) and (17) is at most $(1+3/40)n^2/L$. It remains to bound $m/R$. The shifted cutoff gives

$$
\frac{L}{k(k-1)}
\le D+\frac{D(2.6k+0.64)}{k(k-1)}
\le D+\frac{2.64D}{k-1}.
$$

Since $31/20+43/40+3=45/8$, it suffices to show

$$
2.64(z+31/20)\le (k-1)\left(3+\frac{\ln z-z}{4}\right).
$$

We give the details because a uniform estimate using only $k\ge20$ would lose too much near the upper endpoint. Put $d=z+1.56$ and $v=k+0.8$. Then $L+2\le dv^2$, since $0.01v^2\ge2$. For positive $a,b$ the tangent inequality for the logarithm gives

$$
z\le\ln(ab^2)+d/a-1+2(v/b-1).
$$

We use $\ln(2^m)\le0.7m$ and $\ln y\le y-1$ with $y=ab^2/2^m$. For $(a,b)=(10,20.8)$ we use $\ln(ab^2)\le8.4+ab^2/4096-1$. For $(a,b)=(13,70)$ we use $\ln(ab^2)\le11.2+ab^2/2^{16}-1$. Solving for $z$ and using $k\ge20$ gives

$$
z\le8.47+0.11(k-20),\qquad
z\le11.2+0.032(k-69).
$$

Both right sides dominate the corresponding affine bounds at $k=20$ and have larger slopes.

The following bounds suffice on the three intervals. The first two logarithm bounds use $\ln8\ge2.07$. The last uses $\ln(10.7)\ge\ln8+1-8/10.7>2.30$.

$$
\begin{array}{c|c|c}
z & \text{lower bound for } k-1 & \text{lower bound for }\ln z\\ \hline
{[8.28,8.47]} & 19 & 2.07\\
{[8.47,10.7]} & 19+(z-8.47)/0.11 & 2.07\\
{[10.7,12.61]} & 68+(z-11.2)/0.032 & 2.30
\end{array}
$$

After these substitutions the right side minus the left side is concave on each interval. Substitution at the endpoints gives a difference greater than $0.14$ in each case. This proves (1) throughout this range. $\square$

## Appendix B. Orders with $1\le L\le4096$

The cutoff $k$ determines how much we lose in (5). It need not determine the accuracy of the rounding in (17). We use this freedom when only a few refinements are available.

### B.1. The first 29 heights

We use the edge and triangle argument of Erdős, Goodman, and Pósa [4, Theorem 4]. The weaker estimate $\operatorname{cp}(G)\le n(n+1)/4$ suffices here. Choose a vertex $v$ of minimum degree $d$ and remove edge-disjoint triangles through $v$ until none remains. If $r$ neighbors remain, they form an independent set. In the original graph each of these $r$ vertices has degree at least $d$ and no neighbor among the $r$ vertices. Thus $d+r\le n$ if $r>0$, and the inequality also holds if $r=0$. The triangles and the remaining edges at $v$ cost $(d-r)/2+r\le n/2$. Deleting $v$ and the opposite edges of the triangles leaves a graph on $n-1$ vertices. Induction from the empty graph gives $\operatorname{cp}(G)\le(n-1)n/4+n/2=n(n+1)/4$.

Write $B(L)=3z/4+(\ln z)/4+45/8$. For $L\le16$ we have $B(L)\ge6$ and $L(1+1/n)/4\le6$. For $17\le L\le29$, we have $n\ge32$ and $z\ge2.76$ (indeed, $n>T_{16}>32$ and $L+2>2^4$), so $L(1+1/n)/4\le29\cdot33/128<7.5<B(L)$. This gives (1).

To locate the crossover with $n^2/4$, note that $B(34)>8.63$ and $B(35)<8.66$. For real $L\ge2$ we have $B^\prime(L)=(3+1/z)/(4(L+2))<1/4$. Thus $B(L)<L/4$ first holds at the integer $L=35$.

For (2), the partition into single edges suffices whenever $k=2$. If $k\ge3$, then $L\ge9D_c$. Since $z\ge1$, this first implies $L\ge22$ and then $z\ge2$, so $L>29$.

### B.2. A fixed rounding scale

Suppose $30\le L\le4096$. We use $q=32$ and $3\le k\le q$. In Section 5.4 we may replace $k$ by $q$ in $\lambda,\delta,N$ and the error bound, since the proof uses only $R\le q^2$. We also separate the deficiency tolerance $\gamma=\eta/16$ from the grid spacing $\eta$. In Lemma 3.1 a deficient clique now has total price less than $s_h-\gamma$. The count becomes $n^{h-3}m/(\lambda\gamma)$. Off $J$ we use $\min(C,y_e+\eta+\gamma)$, so an uncapped edge has price at least $p_e+\gamma$. The two induction arguments for capped edges are unchanged. Combining this estimate with (17), the cost beyond (5) is at most

$$
\frac{17}{16}\eta m+C\beta n^2+\frac{3m}{q^4}. \tag{20}
$$

We use the last row of Lemma 4.1 with $Q=q$. The refinement scale is fixed, but $R=\binom k2$ still counts the pairs at the actual cutoff. Thus

$$
\rho=320,\qquad H_0=6,\qquad I=L-8,\qquad X=T_{H_0+I}=T_{L-2}.
$$

The choice $I=L-8$ leaves two levels of the tower for the count of deficient cliques.

In all choices below, $C/\eta+2\le q^5$, $q^{-5}\le\beta\le1$, and $1/\gamma\le q^6$. We have $q^{38}\le X$ and $e^{q^6}\le4^{q^6}\le X$. Hence

$$
\frac X{\lambda\gamma}\le Xq^{38}e^{q^6}\le X^3\le2^X<n.
$$

Here $X^3\le2^X$ follows by induction for $X\ge32$. The count of deficient cliques is therefore at most $n^h/X$. By (8) the mean label is at most $1/\eta$. Since $0.99<(1-1/320)^3$, it remains to check

$$
R\left(1+\ln\frac{1+1/\eta}{2\beta}\right)\le0.99(L-8). \tag{21}
$$

### B.3. Unit costs

For $C=4$ put $\eta=2/x$ and $\beta=(x+2)/(4x^2)$. The argument of the logarithm in (21) equals $x^2$. Using $m\le n^2/2$ in (5) and (20), we need just two inequalities,

$$
R(1+2\ln x)\le0.99(L-8),\qquad
L\left(\frac1{2R}+\frac3{2q^4}+\frac{33}{16x}+\frac2{x^2}\right)\le B(L).
$$

Here are rational checks for the whole range. Write $f$ for the factor multiplying $L$ on the left of the second inequality. The inequality $\ln y\le y-1$ and $0.69\le\ln2\le0.695$ give

$$
d_i(y)=0.69i+1-2^i/y\le\ln y\le0.695i+y/2^i-1=u_i(y).
$$

Since $\ln(139/138)\ge1-138/139=1/139$, $(139/138)^{96}<2$ gives $\ln 2\ge96/139>0.69$. For the upper bound, $(40139/40000)^{200}>2$ gives $\ln 2\le200(139/40000)$. For each interval $[a,b]$ below, set $w=d_u(a+2)$. Substitution gives $w>0$ and

$$
R(1+2u_p(x))\le0.99(a-8),\qquad
bf\le 3w/4+d_v(w)/4+45/8.
$$

Both logarithms are increasing, so this proves the two inequalities throughout the interval. For example, at $L=54$ the choice $k=4$, $x=26$ gives $54f<8.944$ and the lower bound for $B(54)$ exceeds $8.967$. Some of the rational margins are less than $0.001$, so any change in the constants requires checking the endpoints again.

$$
\begin{array}{r|rrrrr@{\qquad}r|rrrrr}
[a,b]&k&p&x&u&v&[a,b]&k&p&x&u&v\\ \hline
30\text{--}31&3&4&21&5&2&288\text{--}359&7&9&432&8&2\\
32\text{--}36&3&5&31&5&2&360\text{--}421&7&11&2359&8&3\\
37\text{--}44&3&6&71&5&2&422\text{--}512&8&10&889&9&3\\
45\text{--}50&3&8&267&6&2&513\text{--}620&9&9&608&9&3\\
51\text{--}52&3&8&520&6&2&621\text{--}740&9&11&2629&9&3\\
53&3&10&998&6&2&741\text{--}899&10&11&1880&10&3\\
54&4&5&26&6&2&900\text{--}1091&11&11&1808&10&3\\
55\text{--}56&4&5&28&6&2&1092\text{--}1317&12&11&2017&10&3\\
57\text{--}61&4&5&34&6&2&1318\text{--}1574&13&11&2393&10&3\\
62\text{--}72&4&6&50&6&2&1575\text{--}1860&14&11&2823&11&3\\
73\text{--}92&4&7&127&6&2&1861\text{--}2205&15&12&3668&11&3\\
93\text{--}108&4&9&643&7&2&2206\text{--}2594&16&12&5024&11&3\\
109\text{--}127&5&6&85&7&2&2595\text{--}3024&17&13&7216&11&3\\
128\text{--}162&5&8&225&7&2&3025\text{--}3463&19&12&3659&12&3\\
163\text{--}189&5&10&1251&7&2&3464\text{--}3985&20&12&4766&12&3\\
190\text{--}236&6&8&242&8&2&3986\text{--}4096&21&13&6895&12&3\\
237\text{--}287&6&10&1133&8&2& & & & & & \\
\end{array}
$$

### B.4. General costs

Suppose $k\ge3$ in (2). Write $D=D_c$. From $32\le L+2\le4098$ we get $3.45\le z\le u_{12}(4098)<8.35$, so $5\le D\le12$. As $Dk^2\le L$, this gives $k\le30$. Take $C=2k$, $\eta=1/(2L)$, and $\beta=1/(6kL)$. Since $2k\le\sqrt L$,

$$
(1+2L)3kL\le3(L+2)^{5/2},\qquad
1+\ln\big((1+2L)3kL\big)\le2D.
$$

The difference between $Dk^2$ and $2DR$ pays for the eight levels reserved in B.2. When $L\le600$, we have $Dk\ge15$. For $L>600$, the inequality $L+2>2^9$ gives $D\ge8$, while $D\le12$ gives $49D\le588<L$ and hence $k\ge7$. In either case $Dk\ge L/100+8$. Thus $2DR\le L-Dk\le0.99(L-8)$, proving (21). In (20) the grid contributes at most $17n^2/(64L)$ because $2m\le n^2$, while $C\beta=1/(3L)$. In units of $n^2/L$, the three terms therefore cost at most

$$
\frac{17}{64}+\frac13+\frac{3\cdot4096}{2\cdot32^4}<\frac7{10}.
$$

Applying (5) for each $2\le j\le k$ completes the proof of (2). $\square$

## Appendix C. Lean formalization

### C.1. Exact partitions

The formalization uses Lean 4.35.0. The file `S66/Partition.lean` defines the integral and fractional partition numbers. Both require total load one on every edge. The integral problem minimizes the number of cliques, and the fractional problem takes the infimum of their total weight. These definitions agree with those used in [12].

Theorem 1.1 is `S66.Discard.AllN.universalCentered`. The declaration quantifies over a finite simple graph and assumes only $n\ge2$. The function `star` returns the least index $i$ with $n\le T_i$, with base value $T_0=1$. The formal statement expands $z$ as $\ln(L+2)$.

For $L>2^{18}$, within `S66.Discard.Reduced`, the proof of Lemma 3.2 separates the cut estimate, `matching_bound`, from the decomposition into matchings, `spread`. The declaration `minimal_mass` then gives (19). In `bothHits` the proof takes the union of the two sets of edges and passes to a minimal deficient subclique. The lemma `roomsC` checks that the two removals use a common iteration count. Lean verifies the three parameter choices of Lemma 4.1 in the proofs for their respective ranges. The comparison with $n^2/4$ in Appendix B.1 is a numerical observation about (1).

Theorem 1.2 is `S66.Discard.AllN.finiteWeighted`. Its conclusion holds separately for every $2\le j\le k$. Taking the minimum gives (2). Extending the costs by zero above $n$ preserves both optima.

### C.2. Covers and decompositions

The formal construction uses $s=t-2$ and $q=5b$. In the namespace `Fibers`, the declarations `cover` and `decomposition` compute the two optima in each model. The declaration `physical_values` gives the cover gap and equality of the two decomposition numbers on the same graph. The declaration `refutation` uses $\epsilon=1/(20t^t)$ and arbitrarily large orders. The isolated vertices in Section 1 are unnecessary for this conclusion because a counterexample for infinitely many orders already rules out an $o(n^t)$ bound. In the supplementary file `Structure.lean`, `Fibers.structure_of_example` proves connectivity and computes the clique number.

### C.3. Reproducing the checks

The archive `Additive-Gaps-Lean-Certo-1.0.zip` contains the Lean sources, dependency manifest, and verification records. After the base modules, the proof uses `Close/Replay.lean` for the common results and the cover construction. The modules in `Lower` prove the estimates in Section 6. In `Push`, the declarations `unitWindow` and `finiteWindow` prove the bounds in Appendix A. The two theorems in `Push/Combined.lean` split at $T_{2^{18}}$. The declarations in the namespace `S66.Discard.AllN` prove Appendix B. The files `Early.lean` and `Final.lean` combine these bounds with the results above height 4096.

The recorded axiom queries use only `propext`, `Classical.choice`, and `Quot.sound`. Certo checked the iteration budget and the three polynomial estimates at the end of Appendix A. Lean proves them independently. For Appendix B, `bands` checks the 33 rows using rational inequalities for the logarithms.

The base target `S66` does not import the supplementary proofs. After building the base library and `Audit`, the command `python AllN/verify.py --fresh` compiles the supplementary modules separately and checks the axiom reports in `AllN/Audit.lean`. The file `04_integrity/SHA256SUMS` in the repository lists the SHA-256 digest of the proof archive.

## Acknowledgments

The author is deeply grateful to his wife María Paz and his children Lucas, Juan Cristóbal, Francisca, Raimundo, and Benjamín for their love, patience, and support.

## Use of artificial intelligence and computational tools

ChatGPT/Codex (OpenAI) assisted with developing and checking the arguments, formalizing the results in Lean, and preparing the manuscript. Certo Math [10] was used to check a linear program for the choice of parameters and polynomial inequalities in the estimates for the mean color, the threshold, and the integer cutoff. Python was used to check finite instances of the cover and decomposition problems. These computations informed the development of the arguments. Finite checks were not treated as proofs of universal statements.

The author remains responsible for the arguments, citations, code, and presentation. No AI system is listed as an author.

## References

[1] J. Balogh, J. He, R. A. Krueger, T. Nguyen, and M. C. Wigal, Clique covers and decompositions of cliques of graphs, *Advances in Combinatorics* (2026), Paper No. 9. <https://doi.org/10.19086/aic.2026.9>

[2] D. Conlon and J. Fox, Graph removal lemmas, in *Surveys in Combinatorics 2013*, London Mathematical Society Lecture Note Series 409, Cambridge University Press (2013), 1–50. <https://doi.org/10.1017/CBO9781139506748.002>

[3] S. Ehard, S. Glock, and F. Joos, Pseudorandom hypergraph matchings, *Combinatorics, Probability and Computing* 29 (2020), 868–885. <https://doi.org/10.1017/S0963548320000280>

[4] P. Erdős, A. W. Goodman, and L. Pósa, The representation of a graph by set intersections, *Canadian Journal of Mathematics* 18 (1966), 106–112. <https://doi.org/10.4153/CJM-1966-014-3>

[5] K. Ford, B. Green, S. Konyagin, J. Maynard, and T. Tao, Long gaps between primes, *Journal of the American Mathematical Society* 31 (2018), 65–105. <https://arxiv.org/abs/1412.5029>

[6] J. Fox, A new proof of the graph removal lemma, *Annals of Mathematics* 174 (2011), 561–579. <https://doi.org/10.4007/annals.2011.174.1.17>

[7] A. Frieze and R. Kannan, Quick approximation to matrices and applications, *Combinatorica* 19 (1999), 175–220. <https://doi.org/10.1007/s004930050052>

[8] A. Henriksson, *Clique partitions above the bipartite threshold – Erdős problem 1017*, preprint (2026). <https://doi.org/10.5281/zenodo.24974618>

[9] J. Kahn, A linear programming perspective on the Frankl–Rödl–Pippenger theorem, *Random Structures & Algorithms* 8 (1996), 149–157. <https://doi.org/10.1002/(SICI)1098-2418(199603)8:2%3C149::AID-RSA5%3E3.0.CO;2-Y>

[10] J. P. Traverso Gianini, *Certo Math*, version 0.41.0, Python package. <https://pypi.org/project/certo-math/0.41.0/>

[11] J. P. Traverso Gianini, *Nearly quadratic additive gaps for edge-clique partitions of split graphs*, preprint 1.0 (2026). <https://doi.org/10.5281/zenodo.24408988>

[12] J. P. Traverso Gianini, *A one-vertex threshold for rounding clique partitions of split graphs*, preprint 1.0 (2026). <https://www.alphaxiv.org/abs/2612.split-graphs-clique-partition-rounding>

[13] W. Zhang, *Clique decompositions and covers for large graphs*, preprint (2026). <https://arxiv.org/abs/2608.25233>
