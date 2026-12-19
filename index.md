# An inertia condition on the limiting Bethe value

## Setting and result

Let a finite loopless graph have labeled edges, possibly parallel. Leg $e$ at either end has space $\mathbb C^{D_e}$ with paired bases. Each vertex carries a Hermitian positive definite matrix $G_v$ on its incident legs. Put $\Omega_e=\sum_i |i,i\rangle$ and $B_e=|\Omega_e\rangle\langle\Omega_e|$. In an $n$-cover, choose the matching on each edge independently and uniformly, the same matching on ket and bra. Let $B_\pi$ be the tensor product of the matched Bell operators, reordered onto the vertex registers. Define

$$
 Z_n=\mathbb E_\pi\operatorname{Tr}\left(B_\pi\bigotimes_v G_v^{\otimes n}\right),
 \qquad p=\lim_{n\to\infty} n^{-1}\log Z_n.
$$

Use one incoming positive definite ray $M_{v,e}$ per incidence. Define

$$
 R_v=\bigotimes_{e\ni v} M_{v,e},\quad Z_v=\operatorname{Tr}(G_vR_v),\quad
 Z_e=\operatorname{Tr}(M_{u,e} M_{v,e}^{\mathsf T}),\quad
 L=\sum_v\log Z_v-\sum_e\log Z_e,\quad b=\exp L.
$$

For edge $e=uv$, let $C_{v,e}$ be the contraction at $v$ with all incoming messages except on $e$, defined by replacing that message with $X$ in $Z_v$ to give $\operatorname{Tr}(C_{v,e}X)$. At a belief propagation (BP) fixed point, $M_{u,e}$ is proportional to $C_{v,e}^{\mathsf T}$ in both orientations. These are precisely the stationary points of $L$. Indeed the two gradients for $M_{v,e}$ are $C_{v,e}/Z_v$ and $M_{u,e}^{\mathsf T}/Z_e$. The radial derivative cancels, so equality on any transverse section gives equality on the whole space. On trace-one inputs all BP updates are uniformly positive since $\lambda_{\min}(G_v)I\le C_{v,e}\le\lambda_{\max}(G_v)I$. This also gives local compactness of the solution set under changes of Grams.

Write $d=\sum_e(D_e^2-1)$. The message domain has real dimension $2d$. Use the real Hessian $H$ of $L$ on message rays, with $G$ fixed. Its inertia at a critical point does not depend on the coordinates.

**Theorem.** Every BP point has at least $d$ strictly positive eigenvalues of $H$. At least one BP point of value $b=e^p$ has exactly $d$ strictly positive eigenvalues. Thus, in the nondegenerate case, one may discard all points except those of signature $(d,d)$. If the remaining values all equal the maximum over the original list, the conjectured selection follows.

The existence of $p$ and the fact that it is some stationary value of $L$ are due to [Zhang and Cui, #2129](https://github.com/OpenRSI-Foundation/physics-commons/issues/2129). See the [input argument](input.md). The theorem is about the existence of a representative of the selected value. It does not impose the same index on every point in a tie.

## 1. A rank bound at every stationary point

Factor $G_v=T_v^\dagger T_v$ with $T_v$ invertible and square. At the chosen BP point set

$$
 A_v=T_vR_v^{1/2}/\sqrt{Z_v},\qquad \rho_v=A_v^\dagger A_v,\qquad
 \psi_e=(M_{u,e}^{1/2}\otimes M_{v,e}^{1/2})\Omega_e/\sqrt{Z_e}.
$$

The marginals of $\rho_v$ and the corresponding unit bond vector agree on their common incidence. In fact they are the two equal gradients above conjugated by $M_{v,e}^{1/2}$. At each message $M$ use the local section $M^{1/2}(I+X)M^{1/2}$, where $X$ is Hermitian and has zero expectation in this marginal. Take a real basis of scores on each section and extend each score by the identity on all other legs when it occurs as an operator.

Use the complex Hilbert–Schmidt inner product, conjugate linear in its first argument. Form a matrix $W$ whose column for score $X$ is $A_v X$ in the summand for vertex $v$ and zero elsewhere. Let $Q=W^\dagger W$. This is strictly positive definite. The scores remain independent on complexification, since single-leg operators summing to zero are scalar on each leg, and centering eliminates scalars. Multiplication by $A_v$ is invertible.

Let $P$ be the entrywise **conjugate** of the direct sum over edges of the Gram matrices of $X\psi_e$ for scores at the two ends. It is positive semidefinite of rank $d$. On each edge the complexified centered scores at one end alone span $\psi_e^\perp$ after application to $\psi_e$, by full Schmidt rank and dimension. Both ends map into this same space.

On the same incidence the $Q$ entry is $\operatorname{Tr}(\rho_v YX)$ and the unconjugated bond entry has the reverse order. Thus $Q$ and $P$ coincide there. On distinct legs the scores commute, so all remaining entries are real. Each trace is separately affine in each message and its first derivatives in these sections vanish at the point. Differentiating its logarithm therefore gives exactly the off-incidence entries, with a minus sign for edges. Consequently

$$
 H=Q-P.
$$

The complex kernel of $P$ has dimension $d$ and is positive for $H$. Since $H$ is real symmetric its positive index over the reals is the same as over the complex numbers. This proves the first assertion.

## 2. The pressure gives the opposite inequality

As a function of the complex factors $T_v$, the pressure is continuous and plurisubharmonic. In fact, changing each Gram within multiplicative Loewner factors $e^{\pm\eta}$ changes each finite normalized log by at most $|V|\eta$. Moreover $Z_n$ is the squared norm of the holomorphic vector formed from the tensor products of $T_v$ acting on all matched Bell vectors, with square roots of their probabilities. Its logarithm is subharmonic along each complex line by Cauchy–Schwarz applied to the vector and its derivative. The submean inequality passes to the limit by local uniform bounds. These follow also by bounding the Grams by scalar multiples of identity and using $\operatorname{Tr}B_\pi=\prod_e D_e^n$.

Suppose first that all stationary points are nonsingular with distinct values. They are then finite and continue smoothly by the implicit function theorem. No others can enter locally by compactness. Continuity and the input theorem force the pressure to agree locally with one smooth stationary branch.

Along a complex line $T_v+z\dot T_v$, take arbitrary $B_v'=\dot T_vR_v^{1/2}/\sqrt{Z_v}$ orthogonal to $A_v$ in each summand and stack them as $B'$. In the following partial derivatives the message coordinates $m$ are held fixed unless explicitly varied. Centering and orthogonality give

$$
 L_{z\bar z}=\|B'\|^2,\qquad L_{mz}=W^\dagger B'.
$$

Indeed the mixed entry for $X$ is $\operatorname{Tr}((A_vX)^\dagger B'_v)$. On the branch $L_m=0$, so that $m_z=-H^{-1}W^\dagger B'$. Differentiating the stationary value using Wirtinger derivatives gives

$$
 0\le p_{z\bar z}=\|B'\|^2-(B')^\dagger W H^{-1} W^\dagger B'.
$$

The columns of $W$ belong to the allowed space. Hence $I-WH^{-1}W^\dagger$ is positive semidefinite there, and is the identity on the orthogonal complement. Eliminate either diagonal block of the Hermitian matrix

$$
 \begin{pmatrix} I & W \\ W^\dagger & H \end{pmatrix}
$$

by an invertible block triangular congruence. Eliminating $H$ gives the negative index of $H$. Eliminating $I$ gives that of $H-W^\dagger W=-P$, exactly $d$. This proves the second assertion for these inputs.

## 3. Degeneracies and ties

In local coordinates the gradient equation $L_m=0$ is a submersion at every zero in joint parameter and message space. Indeed $W^\dagger W>0$ makes the mixed derivative onto, taking twice the real part for real variations of the factors. Thus the zero set is smooth of dimension equal to the real parameter dimension. Its projection to parameters has a critical point exactly when $H$ is singular, by the kernel of its tangent map. Sard's theorem gives a dense set of regular values.

Near a regular value the finitely many branches persist. The Gram differentials of their stationary values at vertex $v$ are $R_v/Z_v$. Two different branches cannot agree in all these derivatives, since partial traces of the products determine the message rays. Every Hermitian variation of $G_v$ is attained by varying its invertible factor. Thus each pairwise tie is locally a hypersurface, and one may avoid all ties by arbitrarily small changes.

Approximate any input by these regular untied inputs and extract a convergent subsequence of the selected points in trace normalization. The limit is stationary and gives the limiting pressure by continuity. Strictly positive eigenvalues there persist along the approximations, so there are at most $d$. Section 1 gives at least $d$.
