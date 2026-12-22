#!/usr/bin/env python3
"""
Five-case a_0 test on the six Genzel et al. (2017) galaxies: Section 6.1, Table 1
of "Gravitational Entropy Escrow" (v0.6.11).

Written after the paper from its Section 6.1 description; the original
calculation was done inline and no script was kept.

Inputs are the best-fit values of Genzel et al. (2017) as tabulated in Table I of
Milgrom (2017), arXiv:1703.06110: redshift z, half-light radius R_1/2 [kpc],
rotation speed V_c(R_1/2) [km/s] and dark-matter fraction zeta_1/2.

For each galaxy:  g_obs = V_c^2 / R_1/2,   g_bar = g_obs (1 - zeta_1/2),
and the residual is Delta = log10(g_obs / g_pred), with g_pred from
  (mu)  the simple function mu(x) = x / (1 + x)
  (nu)  McGaugh's nu(y) = 1 / (1 - exp(-sqrt(y)))

Requires numpy only. Runs in well under a second.
"""

import numpy as np

KPC = 3.085677581e19          # m
C = 2.99792458e8              # m/s
H0 = 70.0 * 1.0e3 / (1.0e3 * KPC)  # 70 km/s/Mpc in 1/s
OMEGA_M, OMEGA_L = 0.315, 0.685
A0 = 1.20e-10                 # m/s^2, Milgrom's canonical value

GALAXIES = [  # name, z, R_1/2 [kpc], V_c [km/s], zeta_1/2
    ("COS4 01351", 0.854, 7.3, 276.0, 0.21),
    ("D3a 6397",   1.500, 7.4, 310.0, 0.17),
    ("GS4 43501",  1.613, 4.9, 257.0, 0.19),
    ("zC 406690",  2.196, 5.5, 301.0, 0.00),
    ("zC 400569",  2.242, 3.3, 364.0, 0.00),
    ("D3a 15504",  2.383, 6.0, 299.0, 0.12),
]


def g_pred_mu(g_bar, a0):
    return 0.5 * g_bar * (1.0 + np.sqrt(1.0 + 4.0 * a0 / g_bar))


def g_pred_nu(g_bar, a0):
    return g_bar / (1.0 - np.exp(-np.sqrt(g_bar / a0)))


def main():
    z = np.array([g[1] for g in GALAXIES])
    r = np.array([g[2] for g in GALAXIES]) * KPC
    v = np.array([g[3] for g in GALAXIES]) * 1.0e3
    zeta = np.array([g[4] for g in GALAXIES])
    g_obs = v**2 / r
    g_bar = g_obs * (1.0 - zeta)

    cases = [
        ("(i)   canonical 1.20e-10",  np.full_like(z, A0)),
        ("(ii)  c H0 / (2 pi)",       np.full_like(z, C * H0 / (2 * np.pi))),
        ("(iii) c H0 / pi^(3/2)",     np.full_like(z, C * H0 / np.pi**1.5)),
        ("(iv)  H(z)-tracking",       A0 * np.sqrt(OMEGA_M * (1 + z)**3 + OMEGA_L)),
        ("(v)   (1+z)^(3/2)",         A0 * (1 + z)**1.5),
        ("bare Lambda-form 9.0e-11",  np.full_like(z, 9.0e-11)),
    ]
    print(f"{'a_0 prescription':<28}{'mean(mu)':>10}{'RMS(mu)':>10}{'mean(nu)':>10}{'RMS(nu)':>10}")
    for name, a0 in cases:
        row = []
        for pred in (g_pred_mu, g_pred_nu):
            d = np.log10(g_obs / pred(g_bar, a0))
            row += [d.mean(), np.sqrt((d**2).mean())]
        print(f"{name:<28}" + "".join(f"{x:>+10.3f}" for x in row))


if __name__ == "__main__":
    main()
