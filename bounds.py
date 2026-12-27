"""Arb interval checks on the whole strip, with no phase grid."""

from flint import arb, ctx


def verify(m, mult=1):
    ell = 1 / (2 * m * arb.pi())
    a = arb(mult) / 4
    v = 1 + 2 * ell**2 / 5
    x = arb(".5", ".5")
    sn, cs = arb(0, 1), arb(0, 1)
    z = a * x * ell**2
    ch = 1 + 2 * (z / 2).sinh() ** 2  # Keep cosh(z)-1 quadratic.
    D = ch + z.sinh() * cs
    assert D > 0
    t = (1 + a * a * ell**6 * arb(".5", ".5")).sqrt()
    q = 4 / (5 * D)
    peak = (v / t**3).root(4)
    lo, hi = peak - ell * arb(".56"), peak - ell * arb(".30")

    def F(u):
        return v * u - t**3 * u**5 / 5 - q * t

    assert F(lo) < 0 and F(hi) > 0, "root bracket"
    h = lo.union(hi)
    slope = v - t**3 * h**4
    assert slope > 0 and h > arb(".5") and h < 2
    beta = v / (t * h) ** 3 - h
    assert beta > 0 and beta < 1
    qx = -q * a * ell**2 * (z.sinh() + ch * cs) / D
    qy = q * z.sinh() * sn / (ell * D)
    ty = a * a * ell**5 * sn * cs / t
    hx = t * qx / slope
    hy = (t * qy + (q + 3 * t * t * h**5 / 5) * ty) / slope
    fac = -1 - 3 * v / (h**4 * t**3)
    bx = fac * hx
    by = fac * hy - 3 * v * ty / (t**4 * h**3)

    def bound(s, r):
        return (s.abs_upper() ** 2 + r.abs_upper() ** 2).sqrt()

    gh, gb = bound(hx, hy), bound(bx, by)
    assert gh < 1 and gb < 1 and a * ell**2 < 1 and t < 2
    print("whole strip", m, "gradient bounds", gh.str(8), gb.str(8))

    # At x=1,y=0 the gradients of the surfaces coincide. The fluxes do not.
    def root(sign):
        target = arb(4) / 5 * (-sign * a * ell**2).exp()
        p = v.root(4)
        left, right = p - ell * arb(".56"), p - ell * arb(".30")
        for _ in range(92):
            mid = (left + right) / 2
            d = v * mid - mid**5 / 5 - target
            if d > 0:
                right = mid
            elif d < 0:
                left = mid
            else:
                raise ArithmeticError("unresolved sign")
        return left.union(right)

    gap = (root(-1) - root(1)) / ell
    assert gap > arb(".230") and gap < arb(".235")
    print("scaled contrast", m, gap.str(18))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    ctx.prec = 192
    for freq in (8, 32, 128, 512):
        verify(freq)
    try:
        verify(32, 3)
    except AssertionError as exc:
        assert str(exc) == "root bracket"
        print("infeasible ripple rejected")
    else:
        raise ValueError("wrong amplitude passed")
