"""Exact elimination for a symmetric degree-ten elliptic identity.

Python 3.10+ standard library only.  All computations over Z or Q.
"""
from collections import defaultdict
from itertools import combinations
from math import comb, gcd

class Poly(dict):
    """Sparse polynomials over Z in x, b, m (in that order)."""
    def __init__(self, p):
        if isinstance(p, int):
            p = {(0,0,0): p}
        super().__init__((k, v) for k,v in p.items() if v)

    def __neg__(self):
        return Poly({k:-v for k,v in self.items()})

    def __add__(self, p):
        out = defaultdict(int, self)
        for k, v in Poly(p).items():
            out[k] += v
        return Poly(out)

    __radd__ = __add__

    def __sub__(self, p):
        return self + (-p)

    def __rsub__(self, p):
        return p + (-self)

    def __mul__(self, p):
        out = defaultdict(int)
        for (i,j,k), a in self.items():
            for (s,t,u), c in Poly(p).items():
                out[i+s,j+t,k+u] += a*c
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out *= self
        return out

    def degree(self, i):
        return max(k[i] for k in self)

    def value_at_b(self, z):
        p = [0]*(self.degree(2)+1)
        for (i,j,k), c in self.items():
            assert i == 0
            p[k] += z**j * c
        return p

def minors():
    x, b, m = (Poly({tuple(int(i==j) for i in range(3)): 1}) for j in range(3))
    # y^2 = C + D y, P=(0,0), -P=(0,b).
    C, D = x**2 * (x-b), (b-1)*x+b
    A, B = -x**2, x+1  # f_P = A + y B
    for _ in range(5):  # multiply by (y - b - m x)^5
        A, B = C*B - (b+m*x)*A, A + (D-b-m*x)*B
    assert min(i for i,j,k in A) >= 5 and min(i for i,j,k in B) >= 5
    trace = 2*A + D*B  # numerator of F + F o [-1]
    assert trace.degree(0) == 10
    a = [Poly({(0,j,k): c*(10//comb(5,r)) for (i,j,k),c in trace.items() if i==r+5})
         for r in range(6)]
    for i,j,k in combinations(range(4),3):
        yield (a[i]*(a[j+1]*a[k+2] - a[k+1]*a[j+2])
               - a[j]*(a[i+1]*a[k+2] - a[k+1]*a[i+2])
               + a[k]*(a[i+1]*a[j+2] - a[j+1]*a[i+2]))

def determinant(M):
    """Bareiss elimination with row pivots."""
    n = len(M)
    sign, prev = 1, 1
    for i in range(n-1):
        for r in range(i,n):
            if M[r][i]:
                break
        else:
            return 0
        if r != i:
            M[r],M[i] = M[i],M[r]
            sign = -sign
        pivot = M[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                num = M[j][k]*pivot - M[j][i]*M[i][k]
                M[j][k], rem = divmod(num, prev)
                assert not rem
        prev = pivot
    return sign*M[-1][-1]

def sylvester(p,q):
    m,n = len(p)-1,len(q)-1
    return determinant([[0]*i+p+[0]*(n-1-i) for i in range(n)]
                     + [[0]*i+q+[0]*(m-1-i) for i in range(m)])

def interpolate(values):
    """Recover an integer polynomial from values at 0,1,...,D."""
    out, base, fact = [0]*len(values), [1], 1
    for i in range(len(values)):
        a, rem = divmod(values[0], fact)
        assert not rem
        for j,c in enumerate(base):
            out[j] += a*c
        base = [0]+base
        for j in range(len(base)-1):
            base[j] -= i*base[j+1]
        fact *= i+1
        values = [b-a for a,b in zip(values, values[1:])]
    return primitive(out)

def primitive(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    if not p:
        return []
    d = gcd(*p)*(1 if p[-1]>0 else -1)
    return [c//d for c in p]

def polygcd(p,q):
    p,q = primitive(p),primitive(q)
    while q:
        while len(p) >= len(q):
            a,b = p[-1],q[-1]
            p = primitive([b*c-a*d for c,d in zip(p,[0]*(len(p)-len(q))+q)])
        p,q = q,p
    return p

def resultant(p,q):
    bound = p.degree(1)*q.degree(2) + q.degree(1)*p.degree(2)
    return interpolate([sylvester(p.value_at_b(z),q.value_at_b(z))
                        for z in range(bound+1)])

def strip(p,q):
    count=0
    assert q[-1]==1 and p
    while len(p)>=len(q):
        coeffs, r = [], list(p)
        while len(r)>=len(q):
            a = r[-1]
            coeffs.append(a)
            for i,c in enumerate(reversed(q)):
                r[-i-1] -= a*c
            assert not r.pop()
        if any(r):
            break
        count += 1
        p = list(reversed(coeffs))
    return count,p


def no_roots(poly, prime):
    assert prime > 1 and all(prime % k for k in range(2,prime))
    assert poly[-1] % prime
    return all(sum(v * pow(x,i,prime) for i,v in enumerate(poly)) % prime
               for x in range(prime))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so all certificate checks are active.")
    f,g,*_ = minors()
    assert [(p.degree(1),p.degree(2)) for p in (f,g)] == [(18,15),(16,14)]
    r = resultant(f,g)
    assert len(r) == 223
    u,r = strip(r,[0,1])
    v,r = strip(r,[-1,-11,1])
    w,r = strip(r,[-3,1])
    assert (u,v,w,len(r)-1,r[-1]) == (80,27,21,67,1024)
    assert no_roots(r,211)
    print("Primitive resultant degree 222 = b^80 (b^2-11b-1)^27 (b-3)^21 R(b)")
    print("R has degree 67, leading coefficient 1024, no root modulo 211.")
    h = polygcd(f.value_at_b(3),g.value_at_b(3))
    cubic = [5,-10,10,-2]
    assert h == [sum(a*b for i,a in enumerate(cubic)
                     for j,b in enumerate(cubic) if i+j==k) for k in range(7)]
    assert no_roots(cubic,7)
    print("At b=3 the primitive gcd is (5-10m+10m^2-2m^3)^2.")
    print("The cubic has no root modulo 7.")
