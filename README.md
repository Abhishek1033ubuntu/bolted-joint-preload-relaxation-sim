# bolted-joint-preload-relaxation-sim

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Numerics: NumPy & SciPy](https://img.shields.io/badge/Numerics-NumPy%20%7C%20SciPy-013243.svg)](https://scipy.org/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-A6CE39.svg)](https://orcid.org/0009-0004-6913-096X)
[![AI Collaboration: Google Gemini](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini-8E75B2.svg)](https://gemini.google.com/)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25340030-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25340030)      

**Bolted Joint Preload Relaxation Under Thermal & Vibrational Cycling: Materials Discovery, Tiered Mitigation & Simulation Study**

* **Author:** Abhishek Singh | UIDAI: 9414 9122 9013    
* **Location:** Madhya Pradesh, India
* **Contact:** abhishek1033@gmail.com | abhishek.s@live.in
* **ORCID:** https://orcid.org/0009-0004-6913-096X
* **GitHub:** https://github.com/Abhishek1033ubuntu
* **License:** MIT License — Copyright (c) 2026 Abhishek Singh

---

## 1. Executive Summary

In high-duty mechanical assemblies exposed to simultaneous thermal and vibrational cycling, clamping force (F<sub>cl</sub>) decays across two coupled regimes: **rotational loosening / interface micro-slip** and **permanent thermo-mechanical bolt elongation** (driven by creep, stress relaxation, cyclic push–pull ratcheting, and differential thermal expansion). Locking washers, anti-clockwise grooved anti-rotation features, and chemical threadlockers address rotational back-off or thread locking, but they cannot stop permanent fastener shank elongation under severe heat and cyclic push–pull loads.

Because specialty alloys and engineered surface systems carry significant material, machining, and qualification costs, deploying them across every bolted joint is economically impractical. This repository establishes a **tiered, simulation-backed engineering and materials-discovery framework** across three action tiers—prioritizing assembly discipline and preload control in lower-to-moderate duty joints while reserving advanced alloy and multi-scale interface discovery for severe thermo-mechanical regimes.

---

![Bolted Joint Preload Relaxation & Challenge Mitigation System](docs/figures/system_overview.png)

---

## 2. Original Case & Case-Study-Specific Challenge

### Original Case Premise
The case begins with a tightened nut–bolt assembly: when stable and undisturbed, friction and elastic equilibrium hold the joint locked with no self-loosening. When introduced to **external turbulence, excess push–pull (cyclic axial/shear) forces, broad-frequency excitation, and thermodynamic variation**, the joint can suffer nut loosening, thread breakage, or—as the central focus of this case study—**the bolt itself cannot withstand the thermo-mechanical stress and permanently elongates**, causing clamping force to drop and the bolted joint to loosen.

### Core Physical Failure Mechanism
When a nut–bolt assembly is properly tightened, axial tension in the bolt shank balances elastic compression in the clamped stack to generate clamping force (F<sub>cl</sub>). When a fastener undergoes permanent elongation (&Delta;L<sub>perm</sub>) from **high-temperature creep, stress relaxation, or cyclic push–pull ratcheting**, its unloaded length increases relative to the clamped stack. Because clamping force comes from elastic recovery of the stretched fastener and compressed joint, any permanent extension directly reduces residual clamping tension:

 * **Clamping Loss Without Nut Back-Off:** Even when directional/anti-clockwise grooved washers, prevailing-torque nuts, or chemical threadlockers prevent rotational loosening, preload still decays if the shank stretches inelastically.

 * **Why Locking Hardware & Chemical Lockers Do Not Solve Elongation:** Anti-rotation features and threadlockers act on thread/bearing friction or thread sealing; they do not increase bulk creep resistance, suppress cyclic push–pull ratcheting, or eliminate differential thermal expansion (&Delta;&alpha; &middot; &Delta;T).

 * **Coupled Thermo-Mechanical & Tribological Drivers:**
   * **Sustained Heat & Creep/Relaxation:** At elevated temperatures, thermally activated dislocation glide/climb and grain-boundary sliding convert elastic elongation into permanent strain over time, eroding residual clamp load.
   * **Broad-Frequency Turbulence & Push–Pull Cycling:** Broadband vibration and asymmetric tension–compression ("push–pull") forces superimpose alternating stress onto preload, accelerating ratcheting and thread/bearing micro-slip.
   * **Differential Thermal Expansion (&Delta;&alpha; &middot; &Delta;T):** Mismatched thermal expansion across the fastener, washers/shims, and clamped members produces cyclic thermal strain swings that can push stress toward yielding during heating or strip preload on cooling.
   * **Embedding & Fretting:** Initial asperity flattening ("embedding") and partial-slip fretting at thread flanks and bearing faces add early settling and surface wear.

### Operational Context & Off-Envelope Triggers
Manufacturers establish defined torque, angle, or stretch limits and specify fastener alloys so operating stresses remain within safe elastic and low-creep margins under rated duty. Severe bolt elongation is most pronounced when:

 * **Operating Envelopes Push to Extremes:** High-output propulsion/racing transients, steep &Delta;T swings, or broadband turbulent push–pull cycles drive stresses near or past conventional limits.

 * **Assembly or Hardware Controls Deviate from Spec:** Incorrect fastener grade, inconsistent thread/bearing lubrication, or misapplied tightening torque/stretch alters actual stress margins.

 * **Packaging & Mass Constraints Restrict Upsizing:** Tight envelope, weight, or boss limits prevent simply increasing bolt size or flange thickness, elevating the value of bulk metallurgy and interface engineering.

---

## 3. How This Case Study Was Developed (Iterative Progression)

This repository evolved through structured analytical and simulation iterations rather than a single static pass:

1. **Problem Statement & Materials Reframing:** Started from coupled thermal-vibrational preload loss, then reframed the core challenge around bulk creep/stress-relaxation resistance, CTE matching (&Delta;&alpha;), and multi-scale tribological interfaces.
2. **Real-World Cost, Hardware & Torque Nuances:** Incorporated economic cost sensitivity across industries, the limits of grooved washers and chemical threadlockers against thermo-mechanical elongation, and why OEM torque/stretch limits and off-spec/off-envelope conditions matter in practice.
3. **Application-Zone Bifurcation & Scored Decision Rubric:** Split applications into practical cost-vs.-performance tiers and built a weighted `0–5` (`0–100`) decision rubric, tested against infrastructure, steam-flange, and hot-section exhaust/turbine examples.
4. **Tier 1–3 Coupled Python Simulations & Sweeps:** Built `NumPy` / `SciPy` models for Tier 1 preload scatter and slip exceedance, Tier 2 steam-flange temperature sweeps and 5th-percentile bolt-circle retention, and Tier 3 high-temperature creep/ratcheting/CTE trajectories (`tier2_temp_sweep.png` and `tier3_temp_and_curves.png`), followed by packaging as an MIT-licensed repository (`bolted-joint-preload-relaxation-sim`).

---

## 4. Application-Zone Bifurcation & Materials Discovery Tracks

| Application Zone | Typical Thermal & Dynamic Profile | Cost Sensitivity | Recommended Solution Tier |
| :--- | :--- | :--- | :--- |
| **Civil & General Infrastructure** | Ambient-to-moderate swings, wind/traffic vibration, high bolt counts | **Very High** | **Tier 1 — Assembly, Spec & Locking:** Standard structural grades, verified preload, locking hardware, periodic inspection. |
| **Heavy Industrial, Energy & Steam Flanges** | 250–350°C cyclic steam/process pressure loads, start-up/shut-down thermal cycles | **Balanced Lifecycle** | **Tier 2 — Controlled Preload & Grade Tuning:** Hydraulic tensioning/stretch control, tuned gasket/washer compliance, established high-temp bolting steels. |
| **Motorsport & High-Output Engines** | High transient heat, steep gradients, reciprocating push–pull loads | **Moderate-to-High** | **Tier 2 / Selective Tier 3:** Calibrated stretch/angle specs baseline; targeted high-temp superalloys on critical head/rod/exhaust joints. |
| **Aviation & Aerospace Propulsion / Hot Sections** | 650–820°C+ dwells, steep &Delta;T, broadband vibration/acoustic loads, tight mass limits | **Reliability-Driven** | **Tier 3 — Advanced Materials Discovery:** Creep-resistant superalloys/ODS/RHEAs, CTE-matched stacks, anti-galling/anti-fretting interfaces. |

### Tier 3 Materials Discovery Pillars

 * **Bulk Creep & Stress Relaxation Resistance:** Precipitation-strengthened superalloys (&gamma;' / &gamma;'' or Co-Ni-Cr-Mo multiphase alloys), oxide-dispersion-strengthened (ODS) alloys, and refractory high-entropy alloys (RHEAs) to resist time-dependent elongation under sustained heat and tensile preload.

 * **Thermal Expansion Matching (&Delta;&alpha;):** Controlled-expansion alloys, matched stack pairings, or tailored interlayers to limit cyclic thermal strain swings (&Delta;&alpha; &middot; &Delta;T).

 * **Tribological Interface Engineering:** Hardened/gradient surfaces and low-shear or nanolaminated/adaptive coatings to mitigate galling, embedding, and fretting micro-slip under cyclic load.

---

## 5. Decision Rubric & Worked Joint Evaluations

Each joint is scored from **0 to 5** across five weighted criteria (Score = &Sigma; w<sub>i</sub> &middot; s<sub>i</sub>; multiply by 20 for a **0–100** scale):

| Criterion | Weight | Low / Controlled (`0–1`) | Moderate (`2–3`) | Severe / Unmet (`4–5`) |
| :--- | :---: | :--- | :--- | :--- |
| **1. Assembly & Spec Integrity** | **20%** | Off-spec part or uncalibrated torque | Moving to angle/stretch or spec audit | Verified spec & preload control; still failing |
| **2. Dominant Failure Mode** | **25%** | Pure rotational back-off or slip | Mixed micro-slip/settling & minor relaxation | Confirmed permanent elongation, creep, or ratcheting |
| **3. Thermal & Dynamic Envelope** | **25%** | Mild heat & steady/light load | Moderate heat/cycles near standard limits | High heat, steep &Delta;&alpha;&Delta;T, or harsh push–pull |
| **4. Geometry & Packaging Limits** | **15%** | Room to upsize bolt or flange | Modest geometric changes possible | Strict mass/space limits; cannot upsize |
| **5. Failure Consequence & Cost** | **15%** | Low risk; tight cost cap | Moderate downtime/repair cost | High safety/uptime penalty justifying alloy cost |

 * **0.0–1.9 (`0–38/100`) &rarr; Tier 1:** Enforce spec verification, preload control, and locking/anti-rotation hardware.

 * **2.0–3.4 (`40–68/100`) &rarr; Tier 2:** Upgrade to controlled tensioning/stretch, joint/gasket compliance, and established high-temp grades.

 * **3.5–5.0 (`70–100/100`) &rarr; Tier 3:** Pursue advanced creep-resistant, CTE-matched, and tribologically engineered materials.

### Worked Joint Evaluations

 * **General Infrastructure Bracket (`1.20 / 5.00` | `24/100` &rarr; Tier 1):** Mild temperature, vibration loosening, and room to upsize favor proper preload and mechanical locking over specialty alloys.

 * **Industrial Steam Flange, 250–350°C (`2.65 / 5.00` | `53/100` &rarr; Tier 2):** Friction scatter and gasket/joint settling dominate over severe superalloy creep; controlled tensioning/stretch and joint compliance protect clamping uniformity.

 * **Hot-Section Exhaust / Turbine Joint, 650–820°C (`4.50 / 5.00` | `90/100` &rarr; Tier 3):** Preload is controlled, yet high temperature, &Delta;&alpha; &middot; &Delta;T, and broadband push–pull drive permanent bolt elongation within tight packaging—justifying advanced material discovery.

---

## 6. Tier 1–3 Simulation Findings

Python (`NumPy` / `SciPy`) simulations across all three tiers evaluate baseline versus mitigated configurations:

### Tier 1 — Assembly Friction Scatter & Lateral Slip (`lat_force_amp = 9,500 N`)

| Configuration | Mean Preload (F<sub>i</sub>) | Preload Spread (CV) | Slip Exceedance Fraction |
| :--- | :---: | :---: | :---: |
| **1A: Standard Torque Scatter** | `33.68 kN` | **`16.2%`** | **`0.936` (`93.6%`)** |
| **1B: Controlled Stretch + Locking** | `32.93 kN` | **`4.0%`** | **`0.000` (`0.0%`)** |

### Tier 2 — Steam Flange Retention Across Temperature (`200–400°C`, `500 Cycles`)

 * **Mean Retention:** `2A_Torque_Base` (`82.1%` in baseline run), `2B_Tensioning_Control` (`83.4%`), and `2B_Tensioning_Plus_Alloy` (`83.5%`) cluster tightly around **82–87%** across 200–400°C.

 * **5th-Percentile (Worst-Tail) Floor:** At `400°C`, the 5th-percentile bolt-circle retention rises from **~75.2%** (`2A_Torque_Base`) to **~81.1%** under tensioning (`2B_Tensioning` and `2B_Tensioning_Alloy` overlapping closely), demonstrating that uniform preload control protects the weakest flange bolts most directly.

### Tier 3 — Hot-Section Creep, Thermal Mismatch & Push–Pull (`550–800°C`, `1,000 hr`, `50,000 Cycles`)

| Material Architecture (750°C Benchmark) | Final Retention (`%`) | Permanent Elongation (&mu;&epsilon;) | Relative Cost Index |
| :--- | :---: | :---: | :---: |
| **3A: Baseline Alloy** | **`0.0%`** (drops early) | **`2,608 &mu;&epsilon;`** | **`1.0x`** |
| **3B: Superalloy + CTE-Matched Stack** | **`72.4%`** (`68.4–76.2%` sweep) | **`217 &mu;&epsilon;`** | **`3.4x`** |
| **3C: Multi-Scale Bulk + Low-Shear Interface** | **`85.0%`** (`82.7–87.4%` sweep) | **`74 &mu;&epsilon;`** | **`4.1x`** |

---

## 7. Simulation Assumptions & Modeling Notes

 * **Computational Nature:** All quantitative figures, sweeps, and trajectories come from parameterized `NumPy` / `SciPy` models and represent conceptual/comparative simulation outputs rather than empirical bench-test measurements.

 * **Tier 1 Assumptions:** Models M16&times;2 nominal geometry (`p = 0.002 m`, `r<sub>t</sub> = 0.0075 m`, `r<sub>n</sub> = 0.0110 m`, `t<sub>nom</sub> = 120 N&middot;m`), uniform friction `U(0.10, 0.24)` for uncalibrated torque (`1A`) versus `4.0%` normal preload scatter and higher lateral slip resistance (`0.36 * F<sub>i</sub>` vs. `0.22 * F<sub>i</sub>`) for controlled stretch + locking (`1B`).

 * **Tier 2 Assumptions:** Models `500` thermal/pressure cycles with `F<sub>i,target</sub> = 85,000 N`, `k<sub>b</sub> = 3.2 &times; 10<sup>8</sup> N/m`, baseline `k<sub>j</sub> = 9.5 &times; 10<sup>8</sup> N/m`, `F<sub>ext,amp</sub> = 28,000 N`, `80 mm` grip length, and `&Delta;&alpha; = 1.2 &times; 10<sup>-6</sup> 1/K`, with exponentially decaying gasket settling and steady relaxation.

 * **Tier 3 Assumptions:** Integrates stress relaxation (`d&sigma;/dt = -E<sub>b</sub>(&epsilon;&#775;<sub>creep</sub> + &epsilon;&#775;<sub>ratchet</sub>)`) via `solve_ivp` (`RK45`) over `1,000 hr` (`3.6 &times; 10<sup>6</sup> s`) and `50,000` push–pull cycles from `&sigma;<sub>0</sub> = 520 MPa` and `E<sub>b</sub> = 195 GPa`, subtracting thermal unloading strain `&Delta;&alpha; &middot; &Delta;T` (`T<sub>ref</sub> = 25°C`).

 * **Calibration Caveat:** In the Tier 3 baseline run, `3A_Baseline_Alloy` drops to `0.0%` early at `550–800°C`, and in Tier 2 the two `2B` 5th-percentile curves nearly overlap; future iterations can soften `3A` parameters for gradual baseline decay curves and refine empirical alloy/tribological constants against physical test data.

---

## 8. International Technical References

 * **NASA Preloaded Joint Analysis Methodology (TM-106943):** https://ntrs.nasa.gov/api/citations/19960012183/downloads/19960012183.pdf — Covers preload uncertainty, thermal expansion effects between bolt and joint, embedding/relaxation allowances, and joint stiffness formulations.
 * **NASA Criteria for Preloaded Bolts (NSTS 08307 Rev. A):** https://snebulos.mit.edu/projects/reference/NASA-Generic/NSTS_08307_RevA.pdf — Defines minimum/maximum preload bounds, positive/negative thermal preload terms, and expected preload loss from permanent set.
 * **NASA Investigation of Bolt Preload Relaxation (NTRS 20180003004):** https://ntrs.nasa.gov/api/citations/20180003004/downloads/20180003004.pdf — Examines preload relaxation testing, statistical preload uncertainty combination, and thermal/material joint configurations.
 * **Sandia Guideline for Bolted Joint Design & Analysis:** https://engineeringlibrary.org/reference/bolted-joint-design-analysis-sandia — Reference overview of bolt/joint stiffness models, nut factors, preload control methods, and joint separation/fatigue checks.
 * **Bolt Science — Preload Loss from Stress Relaxation:** https://www.boltscience.com/pages/stress-relaxation.htm — Practical fastener engineering overview of temperature limits and high-temperature alloy selection for stress relaxation.

---

## 9. Repository Layout & MIT License

```
bolted-joint-preload-relaxation-sim/
├── README.md
├── LICENSE
├── sim_bolted_joint_tiers.py
├── tier2_temp_sweep.png
├── tier3_temp_and_curves.png
└── docs/
    ├── Companion_Technical_Appendix.md
    └── figures/
        └── system_overview.png
```
---

## ⚡ Support

| Platform | Link |
| :--- | :--- |
| **PayPal** | [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue.svg?logo=paypal)](https://www.paypal.me/Abhishek1033ubuntu) |
| **GitHub Sponsors** | [![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa.svg?logo=github)](https://github.com/sponsors/Abhishek1033ubuntu) |

---
### LICENSE (MIT)

MIT License

Copyright (c) 2026 Abhishek Singh

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
