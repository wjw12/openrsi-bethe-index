"""Exact polynomial checks for the four-qubit field example. Requires SymPy."""
from itertools import product
from sympy import I, Matrix, Rational, Poly, diff, eye, kronecker_product, symbols

x, y, z, a, e = symbols("x y z a e", real=True)
m = Matrix([[1+z, x-I*y], [x+I*y, 1-z]]) / 2
d = Matrix([int(sum(s)==2) for s in product(range(2), repeat=4)])
X = Matrix([[0,1],[1,0]])
G = eye(16) + 16*a*d*d.T / 6
for i in range(4):
    G += e*kronecker_product(*(X if j==i else eye(2) for j in range(4)))
P = kronecker_product(m,m,m,m)
p = sum(G[i,j]*P[j,i] for i in range(16) for j in range(16)).expand()
q = x*x+y*y
assert (p-1-a*((1-z*z)**2+4*(1-z*z)*q+q*q)-4*e*x).expand()==0
D = (p-sum(v*diff(p,v) for v in (x,y,z))/4).expand()
assert (D-1-a*(1-z*z+2*q)-3*e*x).expand()==0
assert (diff(p,z)/4+a*z*(1-z*z+2*q)).expand()==0
g = (diff(p,x)/4/D).subs({y:0,z:0}).cancel()
assert (g-(a*x*(2+x*x)+e)/(1+a+2*a*x*x+3*e*x)).cancel()==0
print("Dicke trace and output identities passed")
H2 = Matrix([[1,1],[1,-1]])
amp = kronecker_product(*([H2]*4))*d/4
assert list(amp) == [{0:3,2:-1,4:3}.get(sum(bits),0)/Rational(2)
                     for bits in product(range(2),repeat=4)]
assert (sum(abs(j) for j in amp)**2/6-1)==5
print("X basis amplitudes and off-diagonal sum passed")
u = g.subs({x:y,a:3,e:0})
den = 4+6*y*y
num = 3*y*(2+y*y)
Q = (2*num*(2*den**2+num**2)+e*den**3
     -y*den*(3*den**2+4*num**2+3*e*num*den))
assert ((g.subs({x:u,a:2})-y)*den**3*(3+4*u*u+3*e*u)-Q).cancel()==0
t = symbols("t")
half = Rational(1,2)
for l,r in [(-1,-half),(-half,0),(0,1)]:
    coeffs = Poly((Q.subs(y,(l+r*t)/(1+t))*(1+t)**9).cancel(), t).all_coeffs()[::-1]
    assert len(coeffs)==10 and all(Poly(c,e).degree()<=1 for c in coeffs)
    def signs(h):
        return "".join("+" if w>0 else "-" if w<0 else "0"
                       for w in (c.subs(e,h) for c in coeffs))
    print("interval",l,r,"ascending signs",signs(0),signs(Rational(1,4)))
    # Each nonconstant linear coefficient can change sign only at its zero.
    points = {Rational(0),Rational(1,4)}
    for c in coeffs:
        if c.coeff(e):
            h0 = -c.subs(e,0)/c.coeff(e)
            if 0<h0<Rational(1,4):
                points.add(h0)
    pts = sorted(points)
    for h in pts[1:-1]+[(i+j)/2 for i,j in zip(pts,pts[1:])]:
        word = signs(h)
        assert word[0]!=word[-1] and "0" not in (word[0],word[-1])
        word = word.replace("0","")
        assert sum(i!=j for i,j in zip(word,word[1:]))==1
print("One sign variation per interval for every interior field")
# Isolate every distinct real root on the physical line.
for field in (Rational(1,100),Rational(1,5)):
    h = g.subs({x:u,a:2,e:field})
    rootpoly = Poly((h-y).cancel().as_numer_denom()[0],y)
    values = p.subs({y:0,z:0,a:2,e:field}).subs(x,u) * p.subs({y:0,z:0,a:3,e:0}).subs(x,y)/((1+u*y)/2)**4
    print("field",field, "isolated y, multiplicity, approximate b at midpoint")
    for (l,r), mult in rootpoly.intervals(eps=Rational(1,10**14),inf=-1,sup=1):
        Y = (l+r)/2
        U = u.subs(y,Y)
        # Independent product-matrix replay, with neither radius a symbol.
        def weight(radius, k, eps):
            message = (eye(2)+radius*X)/2
            return (G.subs({a:k,e:eps})*kronecker_product(*([message]*4))).trace()
        ratio = weight(U,2,field)*weight(Y,3,0)/((1+U*Y)/2)**4
        assert ratio == values.subs(y,Y)
        assert abs(g.subs({x:U,a:2,e:field})-Y) < Rational(1,10**11)
        print(l,r,mult,ratio.evalf(12))
