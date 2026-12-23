"""Exact minors for normalized order-eight configurations on an elliptic curve."""
from itertools import product, combinations
from contact10 import Poly, polygcd, strip

x,t = Poly({(1,0,0):1}), Poly({(0,1,0):1})
p,q,r = 1-t**2, 2*t, 1+t**2
u = p**2*q**2
C = x*(x+p**4)*(x+q**4)

def mul(s,v):
    a,b=s
    c,d=v
    return (a*c+C*b*d,a*d+b*c)

def sq(s):
    return mul(s,s)

def divx(f,h):
    """Polynomial division by x-h with zero remainder."""
    out=Poly(0)
    while f and f.degree(0):
        n=f.degree(0)
        v=Poly({(i-1,j,k):a for (i,j,k),a in f.items() if i==n})
        out += v
        f -= v*(x-h)
    assert not f
    return out

def divide(s,denoms):
    a,b=s
    for h in denoms:
        a,b=divx(a,h),divx(b,h)
    return (a,b)

def four(sign):
    m=sign*(p**2-q**2)
    return divide(sq(sq((-m*x,Poly(1)))), [0,0])

def eight(a,b,sign):
    z=a*b*(r+a)*(r+b)
    m=r*(a+b)+a*b
    line=sign*(a*b*z-m*x),Poly(1)
    twice=-sign*r**2*x, Poly(1)
    return divide(mul(sq(sq(line)),sq(twice)), [u,u,u,u,0])

def coefficients(f):
    a,b=f
    assert a.degree(0)<=4 and (not b or b.degree(0)<=2)
    assert all(k==0 for k0 in f for (i,j,k) in k0)
    return [Poly({(0,j,0):v for (d,j,k),v in s.items() if d==i})
            for s,l in ((a,[1,2,3,4]),(b,[0,1,2])) for i in l]

def minors(columns):
    a,b,c=columns
    for i,j,k in combinations(range(7),3):
        v=(a[i]*(b[j]*c[k]-b[k]*c[j]) - b[i]*(a[j]*c[k]-a[k]*c[j]) + c[i]*(a[j]*b[k]-a[k]*b[j]))
        if v:
            yield [v.get((0,h,0),0) for h in range(v.degree(1)+1)]

def assess(cols):
    h=[]
    for f in minors(cols):
        h=polygcd(h,f)
    assert h
    deg=len(h)-1
    for factor in ([0,1],[-1,1],[1,1],[1,0,1],[-1,2,1],[-1,-2,1]):
        _,h=strip(h,factor)
    assert h == [1]
    print("gcd degree", deg, "residual", h)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so that all assertions are active.')
    P=coefficients(eight(p,q,1))
    js=[((x+p**4)**4,Poly(0)), ((x+q**4)**4,Poly(0)), four(1), four(-1)]
    for i,f in enumerate(js):
        J=coefficients(f)
        for a,b in product([1,-1],repeat=2):
            s=-1 if i<2 else 1
            if (a,b,s)==(1,1,1):
                continue
            L=coefficients(eight(a*p,b*q,s))
            print(i,a,b,s,end=' ')
            assess([J,P,L])
