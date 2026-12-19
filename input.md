# Why the limit is some BP value

This is the input theorem of Xinglang Zhang and Zhiqing Cui, [proposal #2129](https://github.com/OpenRSI-Foundation/physics-commons/issues/2129). The source arguments are [switching](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/920d3306f85b144e5de16c6e74e7ae8fc963598f/lift/switch.md), [marked limits](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/920d3306f85b144e5de16c6e74e7ae8fc963598f/lift/upper.md) and [selection](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/920d3306f85b144e5de16c6e74e7ae8fc963598f/lift/selection.md). We give the argument here to specify all normalization and dependence on previous work. We use a single-leg swap to see product structure directly. Notation is from the [index theorem](index.md).

## Marking copies

Write $A_n=\mathbb E B_\pi$. For a fixed list of marked vertex copies let $E_n$ be the operator obtained from $A_n/Z_n$ by tracing against the Grams at all unmarked copies. Conjugating on each marked register by its Gram square root gives the corresponding marginal of a state, namely the fully conjugated $A_n/Z_n$. Thus these operators are uniformly bounded for any fixed number of marks.

Along a common subsequence of any sequence tending to infinity, the limits with $k_v$ marked copies per vertex have the form

$$
 \int\bigotimes_v F_v^{\otimes k_v}\,d\mu(F),\qquad
 F_v\succeq0,\quad \operatorname{Tr}(G_v F_v)=1.
$$

Here is the finite-dimensional exchangeability argument. On each register of the conjugated state measure a linearly independent informationally complete positive operator valued measure. Such effects can be made from projectors on basis vectors and their pairwise sums with relative phases $1,i$, normalized by congruence so they sum to identity. Pass to a limiting law of empirical frequencies for all vertex species. Conditional on the counts, separate permutation invariance makes the strings uniform independently across species. Any fixed sample differs from sampling with replacement by a probability of collisions tending to zero. Linear inversion now gives a mixture of tensor powers of trace-one Hermitian matrices. For positivity, test one extra register with a rank-one projector. Its reconstructed expectation integrated against every frequency monomial is nonnegative by the same limiting argument. Nonnegative continuous functions on the product of simplices are uniformly approximated by positive combinations of these monomials, using multinomial sampling with increasing sample sizes. Test the negative part of the expectation, then use a countable dense set of projectors. This gives positivity almost surely. Undoing the square roots proves the formula.

Swapping a single leg between two copies at one vertex leaves $A_n$ invariant under conjugation by the swap, since the matching on this edge alone is uniform. This holds before Gram conjugation in every marked operator containing both copies. Additional marks with arbitrary tests multiply the limiting integrand by polynomials in the entries of the $F_v$. Thus the swap fixes $F_v\otimes F_v$ almost surely, by testing the component differences against their conjugates. Tracing away the second copy gives

$$
 (\operatorname{Tr}F_v)F_v=(\operatorname{Tr}_{\ne e}F_v)\otimes(\operatorname{Tr}_e F_v).
$$

Applying this on every leg yields $F_v=R_v/Z_v$ with trace-one positive semidefinite factors $M_{v,e}$.

## Forced matches

For two marked copies at opposite ends of edge $e$, sandwiching $A_n$ by the Bell operator on those two legs gives the conditional average with the match forced, multiplied by $a_{n,e}=1+(D_e^2-1)/n$. Each matching with the desired pair has one preimage already paired (amplitude $D_e$) and $n-1$ others reconnected (amplitude one). Squaring these amplitudes and averaging gives the factor. Distinct base edges may be forced successively.

Retain the vertex copy at $v$ and contract its designated partner at $u$ against $G_u$. With other fixed marks present, the forced result differs from the ordinary marked operator by $O(1/n)$, using the same normalization $Z_n$. The ordinary operator averages over partners, all partners outside the other marks give identical results, and the finitely many exceptional choices are bounded by the sandwich identity and the marked norm bound. Passing to the limit with extra polynomial tests therefore gives almost surely

$$
 F_v=\operatorname{Tr}_u[(I\otimes G_u)B_e(F_v\otimes F_u)B_e].
$$

Substitution of products and cancellation of the other factors give $M_{v,e}=Z_e C_{u,e}^{\mathsf T}/Z_u$. Trace one forces $Z_e>0$. This is BP and all factors are definite.

## Ratios

Put $r_n=Z_{n-1}/Z_n$, $Z_0=1$, and $a_n=\prod_e a_{n,e}$. Force one full marked layer, one copy of each vertex, with all its edge pairs prescribed. The remaining matching is uniform on $n-1$ layers. Since the product Bell operator $B$ on this layer has rank one, its trace against the marked operator is $a_n r_n$ by the sandwich identity. Likewise two layers give $a_n a_{n-1} r_n r_{n-1}$. In the product mixture the two traces become the first two moments of $Y=1/b$. Therefore along the subsequence

$$
 r_n\longrightarrow\mathbb E Y,\qquad
 r_{n-1}-r_n\longrightarrow \operatorname{Var}(Y)/\mathbb E Y.
$$

The possible values of $Y$ lie in a compact subset of the positive line of empty interior by stationarity and Sard's theorem. All ratio sequences admit the preceding extraction, so ratios are eventually bounded above and away from zero, and their positive increments vanish. If the lower and upper limits differed, choose a number between them outside the set of possible $Y$. At arbitrarily late upward crossings the ratios approach that number. Extracting there gives zero variance and forces it to be a possible value after all. Thus the ratios converge, and the same argument makes their limit a reciprocal BP value. Taking geometric means proves the input theorem.
