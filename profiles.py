"""Exact calculations for Euclidean contact profiles in degrees at most eight.

Run with Python >= 3.10, python-flint 0.9.0, SymPy 1.14.0, without -O.
No input files, randomization, numerical approximation or network access.
"""
from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, lcm

from flint import fmpq, fmpq_mpoly_ctx, fmpz_mpoly_ctx
from sympy import Matrix, Poly, QQ, Rational, expand, groebner, symbols

if not __debug__:
    raise RuntimeError("Run without -O")


def profiles(n, count):
    """Rows are terms, columns are exceptional points. Exclude proportional pairs."""
    low = count - 1
    group = list(permutations(range(count)))
    options = (0, *range(low, n + 1))
    rows = [r for r in product(options, repeat=count)
            if sum(r) == n or n - sum(r) >= 5]
    for T in combinations_with_replacement(rows, 4):
        if any(T.count(r) > 1 and sum(r) == n for r in T):
            continue
        columns = [sorted(m for m in col if m) for col in zip(*T)]
        if any(not col or len(col) > 2 or (col[0] != 2 if count == 3 else col[0] > 4)
               for col in columns):
            continue
        # The number of additional roots, counted with incidences.
        K = sum(sum(r) < n for r in T)
        score = 2*K + sum(2 if len(c) == 1 or c[0] == c[1] else 3 for c in columns)
        if score < n + 6:
            continue
        if any(tuple(sorted(tuple(r[j] for j in g) for r in T)) < T for g in group):
            continue
        shared = next((i for i, c in enumerate(columns) if len(c) == 2), None)
        yield T, shared


z, mu, a, inv = symbols("z mu a inv")


def impossible(eqs, variables, nonzero=1):
    """Membership of 1 in the ideal, with nonzero conditions."""
    polys = [expand(f) for f in eqs] + [inv*nonzero-1]
    result = groebner(polys, inv, *variables, order="grevlex", domain=QQ)
    assert list(result) == [1], result


def vector(p, k):
    P = Poly(p, z)
    return [P.nth(i) for i in range(k+1)]


def moments(p, k):
    return [q/comb(k, i) for i, q in enumerate(vector(p, k))]


def pure(p, k):
    s = moments(p, k)
    return [s[i]*s[j+1]-s[i+1]*s[j] for i, j in combinations(range(k), 2)]


def two_powers(p, k):
    s = moments(p, k)
    return [Matrix(3, 3, lambda i, j: s[i+J[j]]).det()
            for J in combinations(range(k-1), 3)]


def dependent(p, q, h, k):
    M = Matrix([vector(x, k) for x in (p, q, h)])
    return [M[:, J].det() for J in combinations(range(k+1), 3)]


def shared_e3(n, T, j):
    # The first column is infinity, then the roots 0 and -1, then the free exponent.
    C, D, A, B = sorted((r[j], *[r[i] for i in range(3) if i != j], n-sum(r))
                        for r in T)

    def fixed(r):
        return z**r[1]*(z+1)**r[2]

    nonzero = 1

    def monic(r):
        nonlocal nonzero
        k = r[3]
        if k == 0:
            return fixed(r)
        offset = (mu-r[2])/k
        nonzero *= offset*(offset-1)
        return fixed(r)*(z+offset)**k

    h = expand(monic(C)-monic(D))
    if not h:
        return  # the terms would be proportional
    k = n-2
    if A[3] == B[3] == 0:
        eqs = dependent(fixed(A), fixed(B), h, n)
        variables = (mu,)
    elif not (A[3] and B[3]):
        if not A[3]:
            A, B = B, A
        assert A[1] == A[2] == 0
        eqs = dependent((z+a)**A[3], fixed(B), h, n)
        variables = (mu, a)
        nonzero *= a*(a-1)
    elif A[3] == B[3]:
        assert A[3] == k
        eqs = two_powers(h, k)
        variables = (mu,)
    else:
        assert (n, A[3], B[3]) == (8, 6, 5)
        eqs = pure(h-h.coeff(z, 6)*(z+a)**6, 5)
        variables = (mu, a)
        nonzero *= a*(a-1)
    impossible(eqs, variables, nonzero)


def shared_e4():
    p = (z-3)**5*(z+5)**3
    for q in [(z+3)**5*(z-5)**3, (z*z-15)**4]:
        h = expand(p-q)
        for k in (0, 3, 4, 5):
            if k == 5:
                eqs = two_powers(h, 5)
            else:
                g = expand(h-h.coeff(z, 5)*(z+a)**5)
                eqs = vector(g, 4)[k+1:] + pure(g, k)
            impossible(eqs, (a,))


Q = fmpq_mpoly_ctx.get(("u", "v", "t"), "degrevlex")
Z = fmpz_mpoly_ctx.get(("u", "v", "t"), "degrevlex")


def primitive(p):
    terms = p.to_dict()
    denominator = lcm(*(int(c.q) for c in terms.values()))
    q = Z.from_dict({key: int((c*denominator).p) for key, c in terms.items()})
    return q//q.content()


def distinct_means(n, m, b, d):
    """The three finite rows have minor multiplicities m,b,m. Fourth degree d."""
    u, v, t = Q.gens()

    def constants(j):
        return [fmpq(sum(comb(n-j, i)*comb(j, k-i)*(-j)**i*(n-j)**(k-i)
                         for i in range(k+1) if i <= n-j and k-i <= j), comb(n, k))
                for k in range(n+1)]

    def row(j, x, s, w):
        # s = spread squared, w = spread cubed
        c = constants(j)
        return [x**k + sum(comb(k, i)*x**(k-i)*c[i]*
                            (w*s**((i-3)//2) if i % 2 else s**(i//2))
                            for i in range(2, k+1)) for k in range(n+1)]

    A = row(m, 0, u*u, u**3)
    B = row(b, 1, v*v, v**3)
    L = [p+t*(q-p) for p, q in zip(A, B)]
    c = constants(m)
    s = (L[2]-t**2)/c[2]
    w = (L[3]-t**3-3*t*s*c[2])/c[3]
    C = row(m, t, s, w)
    eqs = [s**3-w**2] + [C[i]-L[i] for i in range(4, n-d)]
    R = [(C[n-i]-L[n-i])*fmpq(comb(n, i), comb(d, i)) for i in range(d+1)]
    eqs += [R[i]*R[j+1]-R[i+1]*R[j] for i, j in combinations(range(d), 2)]
    U, V, T = Z.gens()

    def clean(p):
        assert p
        for f in (U, V, T, T-1):
            while p % f == 0:
                p = p//f
        return p//p.content()

    P = [clean(primitive(p)) for p in eqs]
    # Two eliminations with a common anchor at each stage. All surviving
    # nonconstant factors linear over Q are extracted by exact factorization.
    E = [clean(P[1].resultant(h, 2)) for h in P if h != P[1]]
    J = reduce(lambda f, g: f.gcd(g), (E[0].resultant(h, 1) for h in E[1:]))
    assert J and J.degrees()[1:] == (0, 0)
    roots = set()
    for f, _ in J.factor()[1]:
        if f.degrees()[0] == 1:
            coeff = f.to_dict()
            r = -Rational(int(coeff.get((0, 0, 0), 0)), int(coeff[1, 0, 0]))
            if r:
                roots.add(r)
    print("Nonzero rational candidates", (n, m, b, d), sorted(roots), flush=True)
    assert roots == ({-Rational(1, m)} if m == b else {-Rational(1, m), Rational(1)})
    # Interchange A and C, renormalizing the two chosen means to 0 and 1.
    v0, t0 = symbols("v0 t0")

    def form(j, x, r):
        return (z+x-j*r)**(n-j)*(z+x+(n-j)*r)**j

    for r, q in product(roots, repeat=2):
        h = expand(form(m, t0, q*(1-t0))-(1-t0)*form(m, 0, r)-t0*form(b, 1, v0))
        impossible([h.coeff(z, i) for i in range(d+1, n+1)],
                   (v0, t0), v0*t0*(t0-1))


def main():
    unshared = []
    for count in (3, 4):
        counts = Counter()
        for n in range(1, 9):
            for T, j in profiles(n, count):
                counts[n] += 1
                if j is None:
                    shape = sorted(tuple(sorted(h for h in (*r, n-sum(r)) if h)) for r in T)
                    unshared.append((count, n, shape))
                elif count == 3:
                    shared_e3(n, T, j)
                else:
                    assert n == 8
        print("E"+str(count), sorted(counts.items()), flush=True)
    assert sorted(unshared) == sorted([
        (3, 6, [(2, 2, 2)]+[(6,)]*3),
        (3, 7, [(2, 5)]*3+[(7,)]),
        (3, 8, [(2, 6)]*3+[(8,)]),
        (4, 6, [(3, 3)]*2+[(6,)]*2),
        (4, 8, [(3, 5)]*2+[(4, 4), (8,)]),
        (4, 8, [(3, 5)]*4),
    ])
    shared_e4()
    s = moments(z**2*(z+1)**2, 6)
    assert Matrix(4, 4, lambda i, j: s[i+j]).det() == -Rational(11, 810000)
    assert expand((z*z+z-1)**3 + (z*z-z-1)**3 - 2*z**6 + 2) == 0
    for args in [(7, 2, 2, 0), (8, 2, 2, 0), (8, 3, 4, 0), (8, 3, 3, 3)]:
        distinct_means(*args)
    print("All checks passed.")


if __name__ == "__main__":
    main()
