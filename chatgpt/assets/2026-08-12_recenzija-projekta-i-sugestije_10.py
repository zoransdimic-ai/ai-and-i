"""
Nelinearna jednačina polja za Ψ u ε-μ kontinuumu
==================================================
Rešavamo:
    ∇²Ψ + λ(∇Ψ)² = -4πGρ_m/c⁴

U sfernoj simetriji:
    Ψ'' + (2/r)Ψ' + λ(Ψ')² = -4πGρ_m(r)/c⁴

Zatim računamo:
    v(r) = sqrt(r · c² · dΨ/dr)

Cilj: videti da li v(r) postaje konstantno u spoljnim delovima
      bez dodavanja tamne materije.
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# ============================================================
# 1. FIZIČKE KONSTANTE I PARAMETRI GALAKSIJE
# ============================================================
G = 6.674e-11          # gravitaciona konstanta
c = 2.998e8            # brzina svetlosti
M_sun = 1.989e30       # masa Sunca
kpc = 3.086e19         # 1 kpc u metrima

# Parametri galaksije (slično Milky Way, samo vidljiva masa)
M_gal = 1e11 * M_sun    # ukupna masa zvezda + gasa
r_s = 3 * kpc           # scale length (radijus jezgra)
rho_0 = M_gal / (8 * np.pi * r_s**3)  # centralna gustina (za exp sferu)

# Karakteristična akceleracija (za normalizaciju)
a_0 = G * M_gal / r_s**2   # ~ 10^-10 m/s²

print("=" * 60)
print("PARAMETRI GALAKSIJE")
print("=" * 60)
print(f"M_gal  = {M_gal/M_sun:.2e} M_sun")
print(f"r_s    = {r_s/kpc:.1f} kpc")
print(f"rho_0  = {rho_0:.2e} kg/m³")
print(f"a_0    = {a_0:.2e} m/s²")
print(f"GM/c²  = {G*M_gal/c**2:.2e} m  (gravitacioni radijus)")
print(f"r_s/(GM/c²) = {r_s/(G*M_gal/c**2):.2e}")
print("=" * 60)

# ============================================================
# 2. PROFIL GUSTINE (eksponencijalna sfera)
# ============================================================
def rho_m(r):
    """Gustina materije: eksponencijalna sfera"""
    return rho_0 * np.exp(-r / r_s)

def M_enclosed(r):
    """Masa unutar radijusa r (za eksponencijalnu sferu)"""
    x = r / r_s
    return 4 * np.pi * rho_0 * r_s**3 * (2 - np.exp(-x) * (2 + 2*x + x**2))

# ============================================================
# 3. NELINEARNA JEDNAČINA POLJA
# ============================================================
# Uvodimo smene:
#   y1 = Ψ
#   y2 = dΨ/dr
#
# Sistem:
#   dy1/dr = y2
#   dy2/dr = -2*y2/r - λ*y2² - 4πGρ_m/c⁴

def rhs(r, y, lam):
    """Desna strana sistema ODE"""
    Psi, dPsi = y
    
    # Izbegavamo deljenje nulom u r=0
    if r < 1e-6 * r_s:
        # U r=0, član 2*y2/r → 0 (jer y2 ∝ r)
        term_2y_r = 0.0
    else:
        term_2y_r = 2 * dPsi / r
    
    # Izvor od materije
    source = -4 * np.pi * G * rho_m(r) / c**4
    
    # Nelinearni član samointerakcije
    nonlinear = -lam * dPsi**2
    
    d2Psi = -term_2y_r + source + nonlinear
    return [dPsi, d2Psi]

def solve_field(lam, r_max_factor=10, n_points=2000):
    """
    Rešava jednačinu polja za dati λ.
    
    λ = 0   → linearna (Njutnova) jednačina
    λ > 0   → nelinearna samointerakcija (pojačava potencijal)
    """
    r_max = r_max_factor * r_s
    r_eval = np.linspace(1e-3 * r_s, r_max, n_points)
    
    # Početni uslovi u r ≈ 0:
    #   Ψ(0) = 0 (referentna vrednost)
    #   Ψ'(0) = 0 (regularnost)
    y0 = [0.0, 0.0]
    
    sol = solve_ivp(
        lambda r, y: rhs(r, y, lam),
        [r_eval[0], r_eval[-1]],
        y0,
        t_eval=r_eval,
        method='RK45',
        rtol=1e-10,
        atol=1e-14
    )
    
    return sol.t, sol.y[0], sol.y[1]

# ============================================================
# 4. ROTACIONA KRIVA
# ============================================================
def rotation_curve(r, dPsi_dr):
    """
    v(r) = sqrt(r · c² · dΨ/dr)
    
    Napomena: Ψ je bezdimenzioni potencijal (Ψ = Φ/c²).
    U slabom polju, dΨ/dr = g/c², pa je v² = r·g = r·c²·dΨ/dr.
    """
    v_squared = r * c**2 * dPsi_dr
    # Izbegavamo negativne vrednosti (numerička greška)
    v_squared = np.maximum(v_squared, 0)
    return np.sqrt(v_squared)

# ============================================================
# 5. GLAVNI PRORAČUN
# ============================================================
print("\n" + "=" * 60)
print("REŠAVANJE JEDNAČINE POLJA")
print("=" * 60)

# Testiramo nekoliko vrednosti λ
lambdas = [0.0, 0.01, 0.1, 1.0, 10.0]
results = {}

for lam in lambdas:
    try:
        r_arr, Psi_arr, dPsi_arr = solve_field(lam, r_max_factor=10)
        v_arr = rotation_curve(r_arr, dPsi_arr)
        results[lam] = (r_arr, Psi_arr, dPsi_arr, v_arr)
        print(f"λ = {lam:6.3f}  →  Ψ(r_max)/c² = {Psi_arr[-1]:.6e},  "
              f"v(r_max) = {v_arr[-1]/1e3:.1f} km/s")
    except Exception as e:
        print(f"λ = {lam:6.3f}  →  GREŠKA: {e}")

# ============================================================
# 6. GRAFICI
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# --- Grafikon 1: Potencijal Ψ(r) ---
ax1 = axes[0, 0]
for lam in lambdas:
    if lam in results:
        r_arr, Psi_arr, _, _ = results[lam]
        ax1.plot(r_arr / r_s, -Psi_arr, label=f'λ = {lam}')
ax1.set_xlabel('r / r_s')
ax1.set_ylabel('−Ψ(r) = −Φ/c²')
ax1.set_title('Potencijal Ψ(r) za različite λ')
ax1.legend()
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0, 10)

# --- Grafikon 2: dΨ/dr ---
ax2 = axes[0, 1]
for lam in lambdas:
    if lam in results:
        r_arr, _, dPsi_arr, _ = results[lam]
        # Množimo sa r² da vidimo odstupanje od 1/r²
        ax2.plot(r_arr / r_s, -dPsi_arr * (r_arr / r_s)**2, label=f'λ = {lam}')
ax2.set_xlabel('r / r_s')
ax2.set_ylabel('−dΨ/dr · (r/r_s)²')
ax2.set_title('Gradijent potencijala (skaliran)')
ax2.legend()
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 10)

# --- Grafikon 3: Rotaciona kriva ---
ax3 = axes[1, 0]
for lam in lambdas:
    if lam in results:
        r_arr, _, _, v_arr = results[lam]
        ax3.plot(r_arr / r_s, v_arr / 1e3, label=f'λ = {lam}')
ax3.set_xlabel('r / r_s')
ax3.set_ylabel('v(r) [km/s]')
ax3.set_title('Rotaciona kriva v(r)')
ax3.legend()
ax3.grid(True, alpha=0.3)
ax3.set_xlim(0, 10)

# --- Grafikon 4: Log-log prikaz za analizu asimptotike ---
ax4 = axes[1, 1]
for lam in lambdas:
    if lam in results:
        r_arr, _, _, v_arr = results[lam]
        mask = (r_arr > r_s) & (v_arr > 0)
        ax4.loglog(r_arr[mask] / r_s, v_arr[mask] / 1e3, label=f'λ = {lam}')
# Referentne linije
r_ref = np.logspace(0, 1, 100)
ax4.loglog(r_ref, 200 / np.sqrt(r_ref), 'k--', alpha=0.5, label='Kepler (1/√r)')
ax4.loglog(r_ref, 200 * np.ones_like(r_ref), 'r--', alpha=0.5, label='Flat (const)')
ax4.set_xlabel('r / r_s')
ax4.set_ylabel('v(r) [km/s]')
ax4.set_title('Log-log: asimptotsko ponašanje')
ax4.legend()
ax4.grid(True, alpha=0.3, which='both')

plt.tight_layout()
plt.savefig('nonlinear_rotation_curves.png', dpi=150, bbox_inches='tight')
print("\n Grafik sačuvan: nonlinear_rotation_curves.png")
plt.show()

# ============================================================
# 7. ANALIZA ASIMPTOTIKE
# ============================================================
print("\n" + "=" * 60)
print("ANALIZA ASIMPTOTSKOG PONAŠANJA")
print("=" * 60)

for lam in lambdas:
    if lam in results:
        r_arr, _, _, v_arr = results[lam]
        # Uzimamo tačke u spoljnim delovima (r > 5 r_s)
        mask = r_arr > 5 * r_s
        if np.sum(mask) > 10:
            r_out = r_arr[mask]
            v_out = v_arr[mask]
            # Fit: v ∝ r^α
            log_r = np.log(r_out / r_s)
            log_v = np.log(v_out)
            alpha = np.polyfit(log_r, log_v, 1)[0]
            print(f"λ = {lam:6.3f}  →  v(r) ∝ r^{alpha:+.3f}  "
                  f"(0 = flat, -0.5 = Kepler)")