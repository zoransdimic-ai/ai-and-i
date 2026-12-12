"""
Test univerzalnosti λ
=====================
Fiksiramo λ = 1.81258e6 (kritična vrednost za test galaksiju).
Zatim rešavamo jednačinu za niz galaksija sa različitim M i r_s.
Za svaku galaksiju:
  - rešimo interior do r ~ 10 r_s
  - izvučemo C iz spoljašnjeg rešenja
  - izračunamo v_flat (ako je C ≈ 0) ili v(5 r_s)
  - uporedimo sa BTFR
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

G = 6.674e-11
c = 2.998e8
M_sun = 1.989e30
kpc = 3.086e19

lambda_univ = 1.81258e6   # univerzalna vrednost

# Niz galaksija: (M [M_sun], r_s [kpc], ime)
galaxies = [
    (1e8,  0.5,  "Patuljasta"),
    (1e9,  1.0,  "Mala spiralna"),
    (1e10, 2.0,  "Srednja spiralna"),
    (1e11, 3.0,  "Milky Way"),
    (1e12, 10.0, "Gigantska eliptična"),
]

def rho_0_from_M(M, r_s):
    return M / (8 * np.pi * r_s**3)

def rhs(r, y, lam, rho_0, r_s):
    Psi, dPsi = y
    if r < 1e-6 * r_s:
        term = 0.0
    else:
        term = 2 * dPsi / r
    rho = rho_0 * np.exp(-r / r_s)
    source = -4 * np.pi * G * rho / c**2
    return [dPsi, -term - lam * dPsi**2 + source]

def solve_galaxy(M, r_s, lam):
    rho_0 = rho_0_from_M(M, r_s)
    r_max = 30 * r_s
    r_eval = np.linspace(1e-3 * r_s, r_max, 3000)
    sol = solve_ivp(
        lambda r, y: rhs(r, y, lam, rho_0, r_s),
        [r_eval[0], r_eval[-1]], [0.0, 0.0],
        t_eval=r_eval, method='RK45', rtol=1e-10, atol=1e-14
    )
    return sol.t, sol.y[0], sol.y[1]

# Analiza
print(f"{'Galaksija':<20} {'M [M_sun]':<12} {'r_s [kpc]':<10} "
      f"{'C (fit)':<12} {'v(5r_s) [km/s]':<15}")
print("-" * 75)

for M, r_s, name in galaxies:
    M_kg = M * M_sun
    r_s_m = r_s * kpc
    r_arr, Psi, dPsi = solve_galaxy(M_kg, r_s_m, lambda_univ)
    
    # Uzimamo spoljne tačke (10-30 r_s) i fitiramo q = -dPsi
    mask = r_arr > 10 * r_s_m
    r_out = r_arr[mask]
    q_out = -dPsi[mask]
    
    # q = 1/(λr + Cr²)  →  1/q = λr + Cr²
    # Fit: 1/q = λr + Cr²  →  y = a r + b r², gde je a=λ, b=C
    y = 1.0 / q_out
    A = np.vstack([r_out, r_out**2]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    lambda_fit, C_fit = coef
    
    # Brzina na 5 r_s
    idx_5rs = np.argmin(np.abs(r_arr - 5 * r_s_m))
    v_5rs = np.sqrt(np.maximum(-r_arr[idx_5rs] * c**2 * dPsi[idx_5rs], 0))
    
    print(f"{name:<20} {M:<12.1e} {r_s:<10.1f} "
          f"{C_fit:<12.3e} {v_5rs/1e3:<15.1f}")