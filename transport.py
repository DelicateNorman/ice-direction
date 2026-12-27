"""Independent streamline/Jacobian integration and an algebraic branch check."""

import numpy as np
import sympy as sy
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def symbolic():
    x, y, a, t, H = sy.symbols("x y a t H", positive=True)
    D = sy.cosh(a * t**2 * x) + sy.sinh(a * t**2 * x) * sy.cos(y / t)
    r = a * t**3 * sy.sin(y / t)
    assert sy.simplify(sy.diff(1 / D, x) + sy.diff(r / D, y)) == 0
    assert sy.simplify(sy.diff(1 / D, x) - sy.diff(r / D, y)).subs({x: 0, y: 0}) != 0
    cube = 5 * (H - sy.Rational(4, 5)) / H**5
    slip = sy.factor(1 / (cube * H**3) - H)
    assert sy.diff(slip, H).subs(H, 1) == -4
    assert sy.diff(cube, H).subs(H, 1) == 0
    assert sy.diff(cube, H, 2).subs(H, 1) == -20
    print("longitudinal slip", slip, "mass balance exact, reversed tilt rejected")


def follow(m, sign):
    h = 1 / (2 * np.pi * m)
    a = sign / 4
    V = 1 + 0.4 * h * h
    phi = np.linspace(0, 2 * np.pi, 33)[:-1]

    def rhs(x, state):
        u, J = state.reshape(2, -1)
        return a * h**2 * np.r_[np.sin(u), J * np.cos(u)]

    xs = np.linspace(0, 1, 11)
    sol = solve_ivp(
        rhs,
        [0, 1],
        np.r_[phi, np.ones_like(phi)],
        method="DOP853",
        t_eval=xs,
        rtol=1.0e-12,
        atol=1.0e-14,
    )
    assert sol.success
    u, J = np.split(sol.y, 2)
    assert np.min(J) > 0
    q = 0.8 / J
    z = a * xs * h**2
    ans = 0.8 / (np.cosh(z) + np.cos(u) * np.sinh(z))
    err = np.max(abs(q - ans))
    assert err < 8.0e-14
    t = np.sqrt(1 + (a * h**3 * np.sin(u)) ** 2)
    peak = (V / t**3) ** 0.25

    # Solve for slip through the surface-speed constraint at each thickness.
    def flux(H, p):
        beta = V / (p * H) ** 3 - H
        return p**2 * H**4 * (0.8 * H + beta)

    H = np.array(
        [
            brentq(lambda b: flux(b, k) - w, 0.5, mx, xtol=2.0e-15)
            for k, w, mx in zip(t.flat, q.flat, peak.flat)
        ]
    ).reshape(t.shape)
    beta = V / (H * t) ** 3 - H
    assert np.min(beta) > 0 and np.max(beta) < 1
    assert np.max(abs(t**3 * H**3 * (H + beta) - V)) < 1.0e-13
    print("mode, sign, paths, flux error", m, sign, q.size, err)
    return H[0, -1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    symbolic()
    for n in [8, 32, 128, 512]:
        contrast = (follow(n, -1) - follow(n, 1)) * 2 * np.pi * n
        print("transport contrast", n, contrast)
        assert 0.23 < contrast < 0.235
