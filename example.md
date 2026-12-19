# A four-edge family with three distinct Bethe values

Take two vertices with four parallel labeled qubit edges. Write $D$ for the normalized symmetric four-qubit vector of weight two (six equal nonzero computational amplitudes), and $X_i$ for Pauli $X$ on leg $i$. Use

$$
 G_{a,h}=I+16a|D\rangle\langle D|+h\sum_i X_i
$$

with $(a,h)=(2,\epsilon)$ at the left and $(3,0)$ at the right. Throughout $0<\epsilon<1/4$, both Grams are positive definite by the field norm bound $4\epsilon<1$.

**Result.** There are exactly three BP solutions. All are nondegenerate. In increasing order of the signed right input their numbers of strictly positive Hessian eigenvalues are $13,14,12$ out of $24$. The last one uniquely maximizes the Bethe value and gives the random-cover limit. For each fixed field in the interval, selection persists on an open neighborhood allowing arbitrary complex Hermitian perturbations.

## Reduction to two scalar inputs

Use the transpose of the incoming right message as its coordinate. The pairing becomes the ordinary trace product, and the right Gram becomes its transpose, unchanged here.

At either end all messages are equal across edges. Indeed freeze the other two inputs and compare two output legs. By permutation symmetry the outputs are obtained by applying the same linear map to the opposite inputs and normalizing. This map sends every nonzero positive semidefinite matrix to a positive definite matrix by strict positivity of the Gram. It strictly decreases the Hilbert distance of distinct positive rays. If $aM\le N\le bM$ with optimal positive constants, both differences become positive definite under the map for nonproportional inputs. The log ratio of the extreme constants strictly decreases. Doing this at both vertices rules out unequal messages at a fixed point.

Parameterize a trace-one qubit by its Bloch vector $w=(x,q,z)$ and set $r^2=x^2+q^2$. The vertex trace for four equal inputs is

$$
 p_{a,h}(w)=1+a[(1-z^2)^2+4r^2(1-z^2)+r^4]+4hx.
$$

Indeed for each weight-two string there are respectively one, four and one other-or-equal strings at distances zero, two and four. The output vector is $\nabla p/(4p-w\cdot\nabla p)$ by differentiating one slot and using permutation symmetry. The denominator divided by four is $1+a(1-z^2+2r^2)+3hx$. The vertical numerator divided by four is $-az(1-z^2+2r^2)$. Thus the vertical magnitude strictly decreases unless zero. Both vertical components vanish. Equatorially the right vertex preserves direction, while the left numerator adds a nonzero vector in the field direction to a multiple of its input. Neither input can vanish at a fixed point, and both must lie along the field axis with the same sign.

Denote their signed coordinates by $x,y$ at left and right. The fixed equations are

$$
 x=f(y)=\frac{3y(2+y^2)}{4+6y^2},\qquad
 y=g(x)=\frac{2x(2+x^2)+\epsilon}{3+4x^2+3\epsilon x}.
$$

## Counting the roots on the entire field interval

Let $u=3y(2+y^2), v=4+6y^2$. Clearing the positive denominator $v^3(3+4x^2+3\epsilon x)$ of $g(f(y))-y$ gives

$$
 P=2u(2v^2+u^2)+\epsilon v^3-yv(3v^2+4u^2+3\epsilon uv).
$$

Here are the signs of the coefficients in **ascending** order of $t$ after substituting $y=(l+rt)/(1+t)$ and multiplying by $(1+t)^9$. Each coefficient is affine in the field. The [checker](check.py) expands the polynomials exactly.

| Interval $(l,r)$ | Field zero | Field one quarter |
|---|---|---|
| $(-1,-1/2)$ | `++++------` | `+++-------` |
| $(-1/2,0)$ | `---------0` | `--------++` |
| $(0,1)$ | `0+++++++--` | `++++++++--` |

For every interior field each row has exactly one sign change, ignoring zeros. In the second row the last coefficient is strictly positive and the penultimate may change sign. No interval endpoint is a root. Descartes' rule and the opposite endpoint signs give exactly one simple root per interval.

## Hessian on edge differences

The permutation symmetry splits the tangent space into the six homogeneous directions and eighteen directions summing to zero across edges at each vertex. The latter block has nine positive and nine negative eigenvalues.

To see this, the infinitesimal Hilbert norm of a tangent $U$ at $M$ is the eigenvalue range of $M^{-1/2}UM^{-1/2}$ modulo scalars. The same extreme-inequality proof as above shows strict contraction of each nonzero tangent by a fixed one-slot map. Subtract the linearized equations for two edges. The common inputs cancel, leaving the negative of the one-slot derivative on the input difference. In particular a fixed tangent must have all differences zero.

For the inertia claim, the gradient for one message is the difference of two matrices divided individually by their trace pairing with that message. At equality its derivative in the message itself cancels. The derivative in the other inputs at that vertex is the derivative of the normalized output ray followed by the pairing map. The derivative in the opposite message is minus this same pairing map on the opposite tangent. The map is invertible because normalization by a positive pairing is a smooth ray section and pairing of matrices is nondegenerate. Thus multiplying the two same-vertex Hessian blocks by a common $s\in[0,1]$, keeping the mixed pairing unchanged, multiplies each output derivative by $s$ in the kernel equations. The difference contractions still exclude a kernel throughout this path. At $s=0$ the block has only an invertible mixed pairing and its transpose, giving the asserted inertia.

## Homogeneous directions and ordering

Write $p_L(x)=p_{2,\epsilon}(x,0,0)$ and $p_R(y)=p_{3,0}(y,0,0)$. The restricted log quotient is

$$
 L=\log p_L(x)+\log p_R(y)-4\log[(1+xy)/2].
$$

Reflection of both transverse components and reflection of both vertical components are separate symmetries. Thus radial, angular and vertical sectors decouple at axial points. The radial Hessian is

$$
 \frac{4}{(1+xy)^2}
 \begin{pmatrix}g'(x)&-1\\-1& f'(y)\end{pmatrix}.
$$

This follows from $p'_L/p_L=4g/(1+xg)$ and its right counterpart. Direct differentiation gives $f'(y)>0$. The determinant sign is that of the derivative of $g(f(y))-y$, respectively negative, positive and negative. The radial blocks therefore have one, two and one positive directions. The vertical block has mixed entry $-4/(1+xy)$ and diagonal entries $4/(1+xy)$ times the respective vertical update derivatives. Their magnitudes before multiplication are less than one by the vertical formula, so the block is indefinite.

Rotate the signed axial vectors by angles $\theta_L,\theta_R$. The second differential is

$$
 \frac{4xy}{1+xy}(d\theta_L-d\theta_R)^2
 -\frac{4\epsilon x}{p_L(x)} d\theta_L^2.
$$

It is positive definite for the two negative roots and indefinite for the positive root. Including the edge differences gives the claimed totals. Since $d=12$, the [index theorem](index.md) leaves only the positive root.

To check the ordering independently, along $x=f(y)$ the partial derivative in $y$ vanishes. The total derivative has the sign of $g(f(y))-y$ by $f'>0$. Thus the outer negative root exceeds the inner negative root in value. Reflection of both negative inputs to positive strictly raises the quotient since only the field term changes. The unique positive root maximizes the path on its positive half. All solutions lie on this path. Hence the three values are distinct and the selected one is the largest.

Finally each point continues uniquely under small arbitrary Hermitian perturbations by nonsingularity. Compactness excludes additional points, and inertia and strict ordering persist. The size of the neighborhood may depend on the field.
