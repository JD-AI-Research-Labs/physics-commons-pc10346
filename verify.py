"""Finite checks for the point-source balance and fluctuation formulas."""

from collections import Counter, defaultdict
from fractions import Fraction
from random import Random


def trial(seed, n, denom):
    rng = Random(seed)
    stacks = defaultdict(list)

    def simulate(batches, left_first):
        counts, pos, jumps, signs = Counter(), Counter(), Counter(), Counter()
        for m in batches:
            counts[0] += m
            active = {0}
            while active:
                x = (min if left_first else max)(active)
                if pos[x] == len(stacks[x]):
                    stacks[x].append(0 if rng.randrange(denom) == 0
                                     else rng.choice((-1, 1)))
                step = stacks[x][pos[x]]
                pos[x] += 1
                if step:
                    counts[x] -= 1
                    counts[x + step] += 1
                    jumps[x] += 1
                    signs[x] += step
                    active.add(x + step)
                    if counts[x] == 0:
                        active.remove(x)
                elif counts[x] == 1:
                    active.remove(x)
            assert all(v in (0, 1) for v in counts.values())
            assert sum(x * v for x, v in counts.items()) == sum(signs.values())
            assert sum(x*x*v for x, v in counts.items()) == (
                sum(jumps.values()) + 2*sum(x*v for x, v in signs.items()))
            for i in range(min(counts)-1, max(counts)+2):
                if i >= 0:
                    assert jumps[i] == 2*sum((y-i)*v for y, v in counts.items() if y>i) - (
                        2*sum(v for y, v in signs.items() if y>=i)) + signs[i]
                if i <= 0:
                    assert jumps[i] == 2*sum((i-y)*v for y, v in counts.items() if y<i) + (
                        2*sum(v for y, v in signs.items() if y<=i)) - signs[i]
        assert sum(counts.values()) == n
        return counts, pos, jumps, signs

    assert simulate([1]*n, True) == simulate([n], False)


def integrals():
    for rho in [Fraction(1, 5), Fraction(2, 3), Fraction(7, 9)]:
        for t in [Fraction(i, 8) for i in range(9)]:
            r = t / (2*rho)
            def integral(p):
                return rho * r**(p+3) * (
                    Fraction(1, p+1)-Fraction(2, p+2)+Fraction(1, p+3))
            assert 2*integral(0) == t**3 / (12*rho**2)
            assert 8*integral(2) == t**5 / (120*rho**4)


if __name__ == "__main__":
    integrals()
    print("Exact integrated variances: 54")
    for j in range(90):
        trial(10346+j, 5+j%21, 2+j//30)
    print("Sequential and batch replays: 90")
