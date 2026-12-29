"""Davies-corrected struvite supersaturation index and MSMPR CSD."""
from __future__ import annotations

import numpy as np


def davies_gamma(z: int, ionic_strength: float) -> float:
    sq = np.sqrt(max(ionic_strength, 1e-6))
    return float(10.0 ** (-0.509 * (z**2) * (sq / (1.0 + sq) - 0.3 * ionic_strength)))


def struvite_si(ph: float, mg_m: float = 0.004, nh4_m: float = 0.04, p_tot_m: float = 0.003, ionic_strength: float = 0.08, pks: float = 13.26) -> float:
    h = 10.0 ** (-ph)
    k1, k2, k3 = 10**-2.15, 10**-7.20, 10**-12.35
    alpha_po4 = (k1 * k2 * k3) / (h**3 + k1 * h**2 + k1 * k2 * h + k1 * k2 * k3)
    po4 = p_tot_m * alpha_po4
    alpha_nh4 = h / (h + 10**-9.25)
    nh4 = nh4_m * alpha_nh4
    iap = (
        davies_gamma(2, ionic_strength) * mg_m
        * davies_gamma(1, ionic_strength) * nh4
        * davies_gamma(3, ionic_strength) * po4
    )
    return float(np.log10(max(iap, 1e-30)) + pks)


def msmpr_dominant_size_um(growth_rate_um_s: float = 0.04, tau_s: float = 1800.0) -> dict[str, object]:
    l_um = np.linspace(0, 600, 150)
    gtau = growth_rate_um_s * tau_s
    # Mass-weighted dominant crystal size Ld = 3 * G * tau
    n_norm = np.exp(-l_um / gtau)
    return {"L_um": l_um, "n_norm": n_norm, "L_dominant_um": float(3.0 * gtau)}
