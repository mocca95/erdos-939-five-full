"""Necessary contact tests for the proof, with exact integer arithmetic."""
from itertools import combinations_with_replacement
from functools import lru_cache


@lru_cache(None)
def parts(n, lo=1):
    if n == 0:
        return ((),)
    return tuple((a,) + rest for a in range(lo, n + 1)
                 for rest in parts(n - a, a))


@lru_cache(None)
def group(entries, room, budget):
    """Report profiles. Indices distinguish the four boundary sections."""
    if budget < 0 or len(entries) > 2 * room:
        return frozenset()
    if not entries:
        return frozenset({()})
    (a, i), *tail = entries
    m = (4 + a) // a
    ans = {(m,) + t for t in group(tuple(tail), room-1, budget)}
    for k, (b, j) in enumerate(tail):
        if i == j:
            continue
        extra = a + b - 3 + int(a == b) - max(a-2, 0) - max(b-2, 0)
        rest = tuple(tail[:k] + tail[k+1:])
        ans.update((m,) + t for t in group(rest, room-1, budget-extra))
    return frozenset(ans)


def profiles(d):
    rows = [p for p in parts(d) if sum(a < 5 for a in p) <= 3]
    for pp in combinations_with_replacement(rows, 4):
        short = tuple(sorted((a, i) for i, p in enumerate(pp) for a in p if a < 5))
        if len(short) > 6:
            continue
        budget = 3*d - 6 - sum(max(0, a-2) for p in pp for a in p)
        for t in sorted(group(short, 3, budget)):
            if sum(30 - 30//m for m in t) < 60:
                yield t, pp


def report():
    for d in range(2, 11):
        cases = list(profiles(d))
        strings = sorted({''.join(map(str, t)) or '-' for t, _ in cases})
        print(d, len(cases), *strings)
        for t, patterns in cases:
            if (d == 5 and t == (5, 2, 2)) or (d == 10 and t in ((), (2,))):
                print("   ", t, patterns)


if __name__ == "__main__":
    report()
