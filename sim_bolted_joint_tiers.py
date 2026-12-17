"""
Bolted Joint Preload Relaxation Simulation Suite (Tier 1 - Tier 3)
Repository: bolted-joint-preload-relaxation-sim
Author: Abhishek Singh
Contact: abhishek1033@gmail.com | abhishek.s@live.in
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
License: MIT License — Copyright (c) 2026 Abhishek Singh
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def tier1_preload_and_slip(
    n_samples: int = 2000,
    t_nom: float = 120.0,           # N*m nominal torque
    pitch: float = 0.002,           # m (M16x2 nominal scale)
    r_t: float = 0.0075,            # m effective thread radius
    r_n: float = 0.0110,            # m under-nut bearing radius
    beta: float = np.deg2rad(30.0), # half-thread angle
    lat_force_amp: float = 9500.0,  # N cyclic lateral/transverse load amplitude
    seed: int = 42,
):
    """Compare uncalibrated torque scatter (1A) vs. stretch/angle + locking (1B)."""
    rng = np.random.default_rng(seed)

    # Case 1A: Uncalibrated torque + wide friction scatter + plain interface
    mu_t_1a = rng.uniform(0.10, 0.24, size=n_samples)
    mu_n_1a = rng.uniform(0.10, 0.24, size=n_samples)
    denom_1a = (pitch / (2.0 * np.pi)) + mu_t_1a * (r_t / np.cos(beta)) + mu_n_1a * r_n
    fi_1a = t_nom / denom_1a
    slip_cap_1a = 0.22 * fi_1a
    slip_ratio_1a = lat_force_amp / slip_cap_1a

    # Case 1B: Controlled stretch/angle preload + tighter spread + locking/lubrication
    target_fi = float(np.median(fi_1a))
    fi_1b = rng.normal(loc=target_fi, scale=0.04 * target_fi, size=n_samples)
    slip_cap_1b = 0.36 * fi_1b
    slip_ratio_1b = lat_force_amp / slip_cap_1b

    return {
        "1A_Torque_Scatter": {
            "mean_Fi_kN": float(np.mean(fi_1a) / 1e3),
            "cv_Fi_pct": float(100.0 * np.std(fi_1a) / np.mean(fi_1a)),
            "slip_exceed_frac": float(np.mean(slip_ratio_1a > 1.0)),
        },
        "1B_Stretch_And_Lock": {
            "mean_Fi_kN": float(np.mean(fi_1b) / 1e3),
            "cv_Fi_pct": float(100.0 * np.std(fi_1b) / np.mean(fi_1b)),
            "slip_exceed_frac": float(np.mean(slip_ratio_1b > 1.0)),
        },
    }


def tier2_steam_flange_cycles(
    n_cycles: int = 500,
    fi_target: float = 85_000.0,
    kb: float = 3.2e8,
    kj_base: float = 9.5e8,
    f_ext_amp: float = 28_000.0,
    mode: str = "2A_Torque_Base",
    seed: int = 101,
):
    """Single-trajectory Tier 2 steam flange simulation at ~300°C peak swing."""
    rng = np.random.default_rng(seed)
    presets = {
        "2A_Torque_Base": (0.18, 1.00, 1.8e-4, 1.2e-4),
        "2B_Tensioning_Control": (0.04, 0.85, 6.0e-5, 1.0e-4),
        "2B_Tensioning_Plus_Alloy": (0.04, 0.85, 5.0e-5, 3.0e-5),
    }
    if mode not in presets:
        raise ValueError(f"Unknown Tier 2 mode: {mode}")

    cv_init, kj_scale, g_rate, r_rate = presets[mode]
    fi_0 = float(fi_target * rng.normal(1.0, cv_init))
    kj = kj_scale * kj_base
    k_eff = (kb * kj) / (kb + kj)
    phi = kb / (kb + kj)

    u_inel_cum = 0.0
    retention_hist = np.empty(n_cycles + 1)
    retention_hist[0] = 1.0

    for cyc in range(1, n_cycles + 1):
        temp_swing = 300.0 * (0.85 + 0.15 * np.sin(2.0 * np.pi * cyc / 50.0))
        u_th_cycle = 1.2e-6 * temp_swing * 0.08
        du_inel = (g_rate * np.exp(-cyc / 120.0) + r_rate) * (temp_swing / 300.0) * 1e-5
        u_inel_cum += du_inel
        f_cl_min = fi_0 - k_eff * (u_th_cycle + u_inel_cum) - phi * f_ext_amp
        retention_hist[cyc] = max(0.0, f_cl_min / fi_0)

    return retention_hist


def tier2_steam_flange_sweep(
    temps_c=(200.0, 250.0, 300.0, 350.0, 400.0),
    n_cycles: int = 500,
    n_bolts: int = 200,
    fi_target: float = 85_000.0,
    kb: float = 3.2e8,
    kj_base: float = 9.5e8,
    f_ext_amp: float = 28_000.0,
    seed: int = 101,
):
    """Sweep peak temperature across Tier 2 modes and track mean + 5th-percentile retention."""
    rng = np.random.default_rng(seed)
    modes = {
        "2A_Torque_Base": (0.18, 1.00, 1.8e-4, 1.2e-4),
        "2B_Tensioning": (0.04, 0.85, 6.0e-5, 1.0e-4),
        "2B_Tension_Alloy": (0.04, 0.85, 5.0e-5, 3.0e-5),
    }
    results = {m: {"mean": [], "p05": []} for m in modes}

    for mode, (cv_init, kj_scale, g_rate, r_rate) in modes.items():
        fi_0 = fi_target * rng.normal(1.0, cv_init, size=n_bolts)
        kj = kj_scale * kj_base
        k_eff = (kb * kj) / (kb + kj)
        phi = kb / (kb + kj)

        for tc in temps_c:
            u_inel = np.zeros(n_bolts)
            d_alpha = 1.2e-6
            for cyc in range(1, n_cycles + 1):
                t_cyc = tc * (0.85 + 0.15 * np.sin(2.0 * np.pi * cyc / 50.0))
                u_th = d_alpha * max(0.0, t_cyc - 25.0) * 0.08
                du = (g_rate * np.exp(-cyc / 120.0) + r_rate) * (t_cyc / 300.0) * 1e-5
                u_inel += du
            f_cl_min = fi_0 - k_eff * (u_th + u_inel) - phi * f_ext_amp
            ret_pct = 100.0 * np.maximum(0.0, f_cl_min / fi_0)
            results[mode]["mean"].append(float(np.mean(ret_pct)))
            results[mode]["p05"].append(float(np.percentile(ret_pct, 5)))

    return np.array(temps_c), results


def tier3_high_temp_push_pull(
    t_final_s: float = 3.6e6,
    sigma_0: float = 520e6,
    e_bolt: float = 195e9,
    temp_k: float = 1023.15,
    n_push_pull_cycles: int = 50_000,
    profile: str = "3A_Baseline_Alloy",
):
    """Single-point Tier 3 simulation combining creep relaxation, push-pull ratcheting, and CTE swing."""
    r_gas = 8.314
    profiles = {
        "3A_Baseline_Alloy": (4.0e-28, 4.2, 270_000.0, 1.8e-8, 3.5e-6, 1.0),
        "3B_Superalloy_CTE_Matched": (3.5e-31, 4.0, 330_000.0, 4.5e-9, 0.8e-6, 3.4),
        "3C_MultiScale_Tribological": (2.0e-31, 3.9, 335_000.0, 1.5e-9, 0.5e-6, 4.1),
    }
    if profile not in profiles:
        raise ValueError(f"Unknown Tier 3 profile: {profile}")

    a_creep, n_exp, q_creep, ratchet_per_cycle, d_alpha, rel_cost = profiles[profile]
    delta_t = max(0.0, (temp_k - 273.15) - 25.0)
    eps_th_swing = d_alpha * delta_t

    def rhs(_t, y):
        sigma = max(y[0], 1.0)
        eps_dot = a_creep * (sigma ** n_exp) * np.exp(-q_creep / (r_gas * temp_k))
        eps_dot_ratchet = ratchet_per_cycle * (n_push_pull_cycles / t_final_s) * (sigma / sigma_0)
        return [-e_bolt * (eps_dot + eps_dot_ratchet)]

    t_eval = np.linspace(0.0, t_final_s, 200)
    sol = solve_ivp(rhs, (0.0, t_final_s), [sigma_0], t_eval=t_eval, method="RK45")

    sigma_end = float(sol.y[0, -1])
    sigma_effective_end = max(0.0, sigma_end - e_bolt * eps_th_swing)
    retention_end = sigma_effective_end / sigma_0
    perm_elong_strain = max(0.0, (sigma_0 - sigma_end) / e_bolt)

    return {
        "final_retention_pct": 100.0 * retention_end,
        "perm_elong_microstrain": 1e6 * perm_elong_strain,
        "rel_cost_index": rel_cost,
        "time_hr": sol.t / 3600.0,
        "retention_curve_pct": 100.0 * np.maximum(0.0, (sol.y[0] - e_bolt * eps_th_swing) / sigma_0),
    }


def tier3_sweep_and_trajectories(
    temps_c=(550.0, 600.0, 650.0, 700.0, 750.0, 800.0),
    t_final_s: float = 3.6e6,
    sigma_0: float = 520e6,
    e_bolt: float = 195e9,
    n_push_pull_cycles: int = 50_000,
):
    """Sweep temperature across Tier 3 profiles and extract 750°C time trajectories."""
    r_gas = 8.314
    profiles = {
        "3A_Baseline_Alloy": (4.0e-28, 4.2, 270_000.0, 1.8e-8, 3.5e-6),
        "3B_Superalloy_CTE": (3.5e-31, 4.0, 330_000.0, 4.5e-9, 0.8e-6),
        "3C_MultiScale_Trib": (2.0e-31, 3.9, 335_000.0, 1.5e-9, 0.5e-6),
    }

    sweep_out = {p: [] for p in profiles}
    traj_750c = {}

    for prof, (a_cr, n_exp, q_cr, ratch, d_alpha) in profiles.items():
        for tc in temps_c:
            temp_k = tc + 273.15
            delta_t = max(0.0, tc - 25.0)
            eps_th = d_alpha * delta_t

            def rhs(_t, y):
                sig = max(y[0], 1.0)
                eps_dot = a_cr * (sig ** n_exp) * np.exp(-q_cr / (r_gas * temp_k))
                eps_ratch = ratch * (n_push_pull_cycles / t_final_s) * (sig / sigma_0)
                return [-e_bolt * (eps_dot + eps_ratch)]

            t_eval = np.linspace(0.0, t_final_s, 150)
            sol = solve_ivp(rhs, (0.0, t_final_s), [sigma_0], t_eval=t_eval, method="RK45")
            ret_curve = 100.0 * np.maximum(0.0, (sol.y[0] - e_bolt * eps_th) / sigma_0)
            sweep_out[prof].append(float(ret_curve[-1]))

            if abs(tc - 750.0) < 1e-6:
                traj_750c[prof] = (sol.t / 3600.0, ret_curve)

    return np.array(temps_c), sweep_out, traj_750c


def plot_results(t2_temps, t2_res, t3_temps, t3_sweep, traj_750c):
    """Save Tier 2 and Tier 3 figures."""
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for mode, vals in t2_res.items():
        ax.plot(t2_temps, vals["mean"], marker="o", label=f"{mode} (mean)")
        ax.plot(t2_temps, vals["p05"], linestyle="--", marker="x", label=f"{mode} (5th pct)")
    ax.set_title("Tier 2 Steam Flange Retention Across Temperature (500 Cycles)")
    ax.set_xlabel("Peak Temperature (°C)")
    ax.set_ylabel("Residual Preload (%)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig("tier2_temp_sweep.png", dpi=150)
    plt.close(fig)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
    for prof, vals in t3_sweep.items():
        ax1.plot(t3_temps, vals, marker="o", label=prof)
    ax1.set_title("Tier 3 Retention vs. Temperature (1000 hr)")
    ax1.set_xlabel("Temperature (°C)")
    ax1.set_ylabel("Final Preload Retention (%)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    for prof, (hrs, curve) in traj_750c.items():
        ax2.plot(hrs, curve, label=prof)
    ax2.set_title("Tier 3 Retention Over Time at 750°C")
    ax2.set_xlabel("Operating Time (hr)")
    ax2.set_ylabel("Preload Retention (%)")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig("tier3_temp_and_curves.png", dpi=150)
    plt.close(fig)


def main():
    print("=== TIER 1: ASSEMBLY & SLIP SCREEN ===")
    for k, v in tier1_preload_and_slip().items():
        print(
            f"  {k}: mean Fi={v['mean_Fi_kN']:.2f} kN, CV={v['cv_Fi_pct']:.1f}%, "
            f"slip_exceed_frac={v['slip_exceed_frac']:.3f}"
        )

    print("\n=== TIER 2: 250-350°C STEAM FLANGE (500 CYCLES) ===")
    for mode in ["2A_Torque_Base", "2B_Tensioning_Control", "2B_Tensioning_Plus_Alloy"]:
        hist = tier2_steam_flange_cycles(mode=mode)
        print(f"  {mode}: initial={hist[0]*100:.1f}%, after_500_cycles={hist[-1]*100:.1f}%")

    print("\n=== TIER 3: 750°C HOT-SECTION + PUSH-PULL (1000 HR) ===")
    for prof in ["3A_Baseline_Alloy", "3B_Superalloy_CTE_Matched", "3C_MultiScale_Tribological"]:
        res = tier3_high_temp_push_pull(profile=prof)
        print(
            f"  {prof}: final_retention={res['final_retention_pct']:.1f}%, "
            f"perm_elong={res['perm_elong_microstrain']:.0f} ueps, rel_cost={res['rel_cost_index']:.1f}x"
        )

    t2_t, t2_r = tier2_steam_flange_sweep()
    t3_t, t3_s, traj = tier3_sweep_and_trajectories()
    plot_results(t2_t, t2_r, t3_t, t3_s, traj)
    print("\nSaved tier2_temp_sweep.png and tier3_temp_and_curves.png")


if __name__ == "__main__":
    main()
