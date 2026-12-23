"""Reproduce the short census and elementary exact checks for families.tex."""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd
from census import profiles, report

if not __debug__:
    raise RuntimeError("Run without -O so all checks are active.")


def determinant(a):
    indices = range(3)
    return sum((-1)**sum(p[i] > p[j] for i in indices for j in indices if i < j)
               * a[0][p[0]] * a[1][p[1]] * a[2][p[2]] for p in permutations(indices))


def jet(u, last):
    # y^5 = P.  Use 5P y' = P' y with constant term y(0)=1.
    P = [1,5*u,10*u,10*u,5*u,u,0]
    y = [Q(1)]
    for j in range(1, last+1):
        y.append(sum((Q(6,5)*i-j)*P[i]*y[j-i] for i in range(1,j+1))/j)
    return determinant([[y[j], y[j-1], sum(y[i]*y[j-i] for i in range(j+1))]
                        for j in (3,4,last)])


def full(n):
    if n < 1:
        return False
    p = 2
    while p*p <= n:
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        if 0 < k < 5:
            return False
        p += 1
    return n == 1


def examples():
    # An elementary check, not an exhaustive search.
    for a,b,c,d in [
        (2**8*3**10*5**7,2**12*23**6,11**5*13**5,3**7*61**5),
        (2**5*17**6,7**11,2**5*3**6*7**8,3**7*13**7),
    ]:
        assert a+b+c == d and gcd(a,b,c) == 1 and len({a,b,c}) == 3
        assert all(full(z) for z in (a,b,c,d))
        print(f"{a} + {b} + {c} = {d}, jointly primitive and 5-full")
    assert full(1) and not full(16) and full(32) and not full(32*23)


def main():
    report()
    assert [len(list(profiles(d))) for d in range(2,11)] == [0,0,0,4,12,25,75,140,523]
    # The j-th row has entries of degree at most j, j-1, j in u.
    # The degree is thus at most 3+4+5-1=11. Twelve evaluations suffice.
    for u in map(Q, range(-5,7)):
        assert jet(u,5) == Q(24,5)*u**4*(u-1)**4*(u+1)*(u-2)*(2*u-1)
    assert jet(Q(-1),6) == -1152
    print("Sextactic determinant identity and determinant -1152 verified.")
    examples()


if __name__ == "__main__":
    main()
