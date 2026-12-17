# Companion Technical Appendix: Governing Equations & Full Simulation Sweep Tables

**Document Type:** Companion Technical Dossier Section (for PDF / Archival Export)

**Repository:** `bolted-joint-preload-relaxation-sim` (MIT License)

**Lead Author:** Abhishek Singh

**Contact:** abhishek1033@gmail.com | abhishek.s@live.in

**ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)

**GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)

**Copyright:** Copyright (c) 2026 Abhishek Singh

---

## A.1 Governing Equations Across Tiers

### 1. Clamping Force & Joint Load Factor

For an elastic fastener of axial stiffness $k_b$ clamping a stack of effective axial stiffness $k_j$ with initial preload $F_i$, external separation force $F_{\text{ext}}(t)$, thermal elongation $\Delta u_{\text{th}}(t)$, and inelastic elongation/settling $\Delta u_{\text{inel}}(t)$, the instantaneous minimum clamping force is:

$$F_{\text{cl}}(t) = F_i - k_{\text{eff}}\Big(\Delta u_{\text{th}}(t) + \Delta u_{\text{inel}}(t)\Big) - \Phi \, F_{\text{ext}}(t)$$

where the effective series stiffness and joint load factor are:

$$k_{\text{eff}} = \frac{k_b k_j}{k_b + k_j}, \qquad \Phi = \frac{k_b}{k_b + k_j}$$

Preload retention is tracked as $\eta_{\text{cl}} = F_{\text{cl,min}} / F_i$ (expressed as a percentage).

### 2. Tier 1: Torque–Preload Scatter & Lateral Micro-Slip

Under nominal tightening torque $T_{\text{nom}}$, thread friction coefficient $\mu_t$, bearing friction coefficient $\mu_n$, thread pitch $p$, effective thread radius $r_t$, half-thread flank angle $\beta$, and nut bearing mean radius $r_n$:

$$F_i = \frac{T_{\text{nom}}}{\dfrac{p}{2\pi} + \mu_t \dfrac{r_t}{\cos\beta} + \mu_n r_n}$$

Lateral slip exceedance occurs when the transverse cyclic load amplitude $F_{\text{lat,amp}}$ exceeds the transverse slip resistance $F_{\text{slip}} = c_{\text{lat}} F_i$, where $c_{\text{lat}}$ captures thread/bearing interface friction and anti-slip locking resistance.

### 3. Tier 2: Cyclic Thermal & Pressure Flange Relaxation

Over $N$ start-up/shut-down and pressure cycles, cyclic peak temperature $T_{\text{cyc}}(k)$ drives differential thermal displacement $\Delta u_{\text{th}}$ across effective grip length $L_{\text{eff}}$ with thermal expansion mismatch $\Delta\alpha$, alongside cumulative inelastic settling/relaxation:

$$\Delta u_{\text{th}}(k) = \Delta\alpha \cdot \max\!\big(0,\, T_{\text{cyc}}(k) - T_{\text{ref}}\big) \cdot L_{\text{eff}}$$

$$\Delta u_{\text{inel},N} = \sum_{k=1}^{N} \left[ r_g \exp\!\left(-\frac{k}{\tau_g}\right) + r_r \right] \frac{T_{\text{cyc}}(k)}{T_{\text{norm}}} \, u_0$$

where $r_g$ and $\tau_g$ govern decaying gasket/interface seating, $r_r$ governs steady cycle-linked relaxation, and $u_0$ scales displacement units.

### 4. Tier 3: Coupled High-Temperature Creep, Ratcheting & CTE Unloading

Under elevated temperature $T$ (in Kelvin), initial preload stress $\sigma_0$, elastic modulus $E_b$, and $N_{\text{pp}}$ cyclic push–pull excursions over duration $t_{\text{final}}$, bolt axial stress $\sigma(t)$ evolves via combined thermally activated creep and cyclic ratcheting:

$$\frac{d\sigma}{dt} = -E_b \left[ A_{\text{cr}}\,\sigma(t)^{n_{\text{cr}}} \exp\!\left(-\frac{Q_{\text{cr}}}{R\,T}\right) + \dot{\varepsilon}_{\text{ratchet}}\big(\sigma(t)\big) \right]$$

$$\dot{\varepsilon}_{\text{ratchet}}\big(\sigma\big) = \varepsilon_{r,\text{cyc}} \left(\frac{N_{\text{pp}}}{t_{\text{final}}}\right) \left(\frac{\sigma}{\sigma_0}\right)$$

At the end of the duty window ($t = t_{\text{final}}$), permanent elongation strain and effective preload retention accounting for thermal expansion mismatch $\Delta\alpha_{\text{stack}}$ across $\Delta T = \max(0, T_{\text{C}} - T_{\text{ref}})$ are:

$$\varepsilon_{\text{perm}} = \max\!\left(0,\, \frac{\sigma_0 - \sigma(t_{\text{final}})}{E_b}\right), \qquad \eta_{\text{cl,final}} = \max\!\left(0,\, \frac{\sigma(t_{\text{final}}) - E_b\,\Delta\alpha_{\text{stack}}\,\Delta T}{\sigma_0}\right)$$

---

## A.2 Complete Tier 2 Sweep Table (200–400°C, 500 Cycles, 200 Bolts)

Parameters: $F_{i,\text{target}} = 85.0\text{ kN}$, $k_b = 3.2 \times 10^8\text{ N/m}$, $k_{j,\text{base}} = 9.5 \times 10^8\text{ N/m}$, $F_{\text{ext,amp}} = 28.0\text{ kN}$, $L_{\text{eff}} = 80\text{ mm}$, $\Delta\alpha = 1.2 \times 10^{-6}\text{ K}^{-1}$, $T_{\text{ref}} = 25^\circ\text{C}$, $T_{\text{norm}} = 300^\circ\text{C}$, $u_0 = 10^{-5}\text{ m}$, $\tau_g = 120\text{ cycles}$.

| Peak Temp (°C) | `2A_Torque_Base` Mean (%) | `2A_Torque_Base` 5th Pct (%) | `2B_Tensioning` Mean (%) | `2B_Tensioning` 5th Pct (%) | `2B_Tension_Alloy` Mean (%) | `2B_Tension_Alloy` 5th Pct (%) |
| --- | --- | --- | --- | --- | --- | --- |
| **200** | 86.9 | 82.0 | 86.8 | 85.9 | 86.8 | 85.9 |
| **250** | 85.6 | 80.9 | 85.6 | 84.6 | 85.7 | 84.7 |
| **300** | 84.7 | 78.9 | 84.6 | 83.4 | 84.5 | 83.6 |
| **350** | 83.9 | 77.9 | 83.4 | 82.3 | 83.5 | 82.4 |
| **400** | 82.5 | 76.6 | 82.3 | 80.9 | 82.4 | 81.3 |

---

## A.3 Complete Tier 3 Sweep Table (550–800°C, 1,000 hr, 50,000 Push–Pull Cycles)

Parameters: $\sigma_0 = 520\text{ MPa}$, $E_b = 195\text{ GPa}$, $t_{\text{final}} = 3.6 \times 10^6\text{ s}$ ($1,000\text{ hr}$), $N_{\text{pp}} = 50,000\text{ cycles}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $T_{\text{ref}} = 25^\circ\text{C}$.

| Temp (°C) | `3A_Baseline_Alloy` Retention (%) | `3A_Baseline_Alloy` Elongation ($\mu\varepsilon$) | `3B_Superalloy_CTE` Retention (%) | `3B_Superalloy_CTE` Elongation ($\mu\varepsilon$) | `3C_MultiScale_Trib` Retention (%) | `3C_MultiScale_Trib` Elongation ($\mu\varepsilon$) |
| --- | --- | --- | --- | --- | --- | --- |
| **550** | 0.0 | 2,025 | 76.2 | 216 | 87.4 | 74 |
| **600** | 0.0 | 2,347 | 74.7 | 216 | 86.4 | 74 |
| **650** | 0.0 | 2,496 | 73.2 | 216 | 85.5 | 74 |
| **700** | 0.0 | 2,570 | 71.7 | 216 | 84.6 | 74 |
| **750** | 0.0 | 2,608 | 70.1 | 217 | 83.6 | 74 |
| **800** | 0.0 | 2,630 | 68.4 | 222 | 82.7 | 74 |

* **Relative Cost Indices:** `3A_Baseline_Alloy` = `1.0x`, `3B_Superalloy_CTE` = `3.4x`, `3C_MultiScale_Trib` = `4.1x`.
* **Modeling Note:** All values are from comparative `NumPy`/`SciPy` simulations; `3A_Baseline_Alloy` is parameterized aggressively enough that thermal + creep/ratcheting unloading exhausts effective clamping retention across 550–800°C, whereas `3B` and `3C` retain 68.4–87.4% across the full sweep.
