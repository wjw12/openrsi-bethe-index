# Comparison with prior sufficient conditions

For the [four-edge family](example.md) we check the following specific criteria, allowing paired unitary changes of bases. We do not assert that every possible gauge transformation, alternative network realization or sharper estimate in the earlier methods fails.

## The two local tests and their convexification

Use [Qian #2232](https://github.com/OpenRSI-Foundation/physics-commons/issues/2232), specifically the [local tests](https://github.com/QingyunQian/OpenProblemHunter/blob/f506ddc89b797ec6f26b35a57f609eae10961def/problems/PC-090201-bethe-selection/proof.md) and [convexification](https://github.com/QingyunQian/OpenProblemHunter/blob/f506ddc89b797ec6f26b35a57f609eae10961def/problems/PC-090201-bethe-selection/fractional.md).

In the notation of the [example](example.md), $P(1/2)=(28263+3388\epsilon)/256>0$. Thus the unique positive root satisfies $y>1/2$ and $x=f(y)>f(1/2)=27/44>1/2$. Work in the Pauli $X$ basis. On each bond the filtered marginal has eigenvalue ratio

$$
 R=\frac{(1+x)(1+y)}{(1-x)(1-y)}>9.
$$

It is simple, so the Schmidt bases are determined up to phases and labels. At a vertex let $u=(1+r)/2,v=(1-r)/2$ for its incoming coordinate $r=x$ or $y$. In this basis the Dicke amplitudes at weights $0,2,4$ are respectively $3,-1,3$ divided by $2\sqrt6$, zero at odd weights, by the fourfold Hadamard transform. The filtered density is $\rho=(\sqrt M)^{\otimes4}G_{a,h}(\sqrt M)^{\otimes4}/Z$ with $M=\operatorname{diag}(u,v)$ and $Z$ the vertex trace.

Every pair marginal has $00,11$ entry $-2a uv(u^2+v^2)/Z$. For filter exponents $s_i\in[0,1]$, the filter is $S=\bigotimes_i\sigma^{-s_i/2}$ with the common bond marginal $\sigma$. If the first local test holds on a set containing the support, partial trace implies commutation with the pair filter for every pair in the set. This follows by tracing the similarity $S^{-1}\rho S$ on the other filtered legs. Two positive exponents contradict the nonzero pair entry. Thus the first test allows total exponent at most one.

If the total is at least two, some pair has sum at least one. For that pair the growing entry of the reduced difference $S^{-1}\rho S-\rho$ changes by a factor $R^{(s_i+s_j)/2}-1>2$ times its old magnitude. This bounds the trace norm below by duality, testing with a single matrix unit on the pair tensored with identity. The second local test requires

$$
 24\|S^{-1}\rho S-\rho\|_1 <16\lambda_{\min}(\rho).
$$

The left side is greater than $96a uv(u^2+v^2)/Z$. Testing on $1111$ bounds the right side above by $16v^4(1+6a-4h)/Z$. Since $u/v>3$ the required inequality fails. Both tests therefore require a total strictly below two. Finite convex combinations preserve this strict inequality. Together the two vertices must allocate four units, an impossibility.

## Coherent blocks and classical cuts

Consider [Qian #2268](https://github.com/OpenRSI-Foundation/physics-commons/issues/2268) and [Zhang and Cui #2394](https://github.com/OpenRSI-Foundation/physics-commons/issues/2394), including Section 4 of the latter.

Neither vertex admits a classical single-leg cut. Across a one-leg split the Dicke vector has two equal Schmidt coefficients. Its projector after partial transpose has eigenvalue $-1/2$ on the antisymmetric combination of the Schmidt pairs. The identity and field together contribute at most $1+4h$, too small to offset $-8a$. Block diagonality on that leg or full separability would imply positive partial transpose. Thus the separable-side sufficient condition fails as well. With no edges removed the graph has more than one independent cycle and multiple BP values.

For the coherent cut extension all cut messages at any fixed point must be diagonal in the cut bases. This uses the normalized off-diagonal contraction in Section 4 of #2394. Briefly, let $r<1$ be the largest absolute message entry normalized by the geometric mean of the two diagonals, over distinct cut symbols. Each contributing block differing on $k$ cut coordinates supplies at most $r^{k-1}$ times the corresponding diagonal geometric mean, with an additional strict factor for $k=2$ by block definiteness. Sum by Cauchy–Schwarz. Thus $r>0$ is impossible. At our maximizing point the cut bases are therefore the $X$ bases up to phases and labels.

A proper nonempty cut set forbids entries connecting cut strings at distance one. In the full $X$ basis the all-zero string couples to a weight-two string flipping exactly one cut and one uncut bit. The block between the cut strings remains nonzero under changes of uncut basis. For all four cuts the binary constant-or-injective rule makes each nonsingleton block a two-string block. Any sum of positive semidefinite blocks of size at most two has sum of absolute off-diagonal entries bounded by its trace, by $2|H_{12}|\le H_{11}+H_{22}$ and the triangle inequality. In the forced basis our off-diagonal sum is

$$
 16a\left[(\sum_s|D_s|)^2-1\right]=80a>16+16a=\operatorname{Tr}G_{a,h}.
$$

This also excludes the full-string block condition of #2268. All these comparisons refer to the displayed family before general small perturbations.
