import random
from fractions import Fraction

def main():
    rng = random.Random(20129)
    for _ in range(5000):
        NA = Fraction(rng.randint(50, 500), 1)
        NB = Fraction(rng.randint(50, 500), 1)
        UA = Fraction(rng.randint(1, int(NA) - 1), 1)
        UB = Fraction(rng.randint(1, int(NB) - 1), 1)
        assert (NA - UA) / NA == 1 - UA / NA
        assert (UB / NB < UA / NA) == ((NA - UA) / NA < (NB - UB) / NB)

        # Intersectional 2x2 threshold
        a00 = Fraction(rng.randint(10, 80), 100)
        rG = Fraction(rng.randint(20, 95), 100)
        rR = Fraction(rng.randint(20, 95), 100)
        theta = Fraction(rng.randint(-10, 30), 100)
        a10 = rG * a00
        a01 = rR * a00
        a11 = rG * rR * a00 - theta
        gam = a10 + a01 - a00 - a11
        assert a00 - a11 == (a00 - a10) + (a00 - a01) + gam
        assert gam == theta - a00 * (1 - rG) * (1 - rR)
        assert (gam > 0) == (a00 * (1 - rG) * (1 - rR) < theta)

        # 3-stage AUD cascade telescoping & bottleneck dominance
        p1L, p2L, p3L = [Fraction(rng.randint(10, 50), 100) for _ in range(3)]
        p1H, p2H, p3H = [Fraction(rng.randint(50, 95), 100) for _ in range(3)]
        assert (p1H * p2H * p3H - p1L * p2L * p3L ==
                (p1H - p1L) * p2H * p3H + p1L * (p2H - p2L) * p3H + p1L * p2L * (p3H - p3L))
        p1 = Fraction(rng.randint(10, 40), 100)
        p2 = p1 + Fraction(rng.randint(5, 40), 100)
        p3 = Fraction(rng.randint(10, 90), 100)
        d = Fraction(rng.randint(1, 20), 100)
        assert ((p1 + d) * p2 * p3 - p1 * p2 * p3) - (p1 * (p2 + d) * p3 - p1 * p2 * p3) == d * (p2 - p1) * p3 > 0

        # Proportional widening vs targeted closure
        aB = Fraction(rng.randint(5, 40), 100)
        aA = aB + Fraction(rng.randint(5, 40), 100)
        lam = Fraction(rng.randint(1, 50), 100)
        da = Fraction(rng.randint(1, 20), 100)
        assert (1 + lam) * aA - (1 + lam) * aB > aA - aB
        assert aA - (aB + da) < aA - aB

    # Exact Lean RatQ witness
    a00, rG, rR, theta = Fraction(1, 5), Fraction(3, 4), Fraction(3, 5), Fraction(1, 25)
    a10, a01, a11 = rG * a00, rR * a00, rG * rR * a00 - theta
    assert a10 + a01 - a00 - a11 == Fraction(1, 50) > 0
    print("HLTH-20129 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
