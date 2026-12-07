"""Plots D: JFET/MOSFET structure and characteristics, FET bias Q-points (computed from the worked examples),
stability factor, linearisation, Bode plot, hfe vs f, CB lab characteristics, CMOS transfer curve, thermal ladder."""
import math
import numpy as np
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch
from figs_common import *


def shockley(vgs, idss, vp):
    return np.where((vgs / vp) <= 1, idss * (1 - vgs / vp) ** 2, 0.0)


def solve_self(idss, vp, rs_k, vg=0.0):
    """intersection of Shockley with V_GS = VG - I_D R_S (I_D in mA, R_S in kΩ); returns (ID, VGS)."""
    # ID = idss (1 - (vg - ID rs)/vp)^2 ; solve numerically, pick root with VGS between VP and (vg) and VGS>=VP
    best = None
    for ID in np.linspace(0, idss * 3, 300001):
        vgs = vg - ID * rs_k
        f = ID - idss * (1 - vgs / vp) ** 2
        if best is None or abs(f) < abs(best[2]):
            if (vgs / vp) <= 1:
                best = (ID, vgs, f)
    return best[0], best[1]


# ---------------------------------------------------------------- JFET structure / operation
def jfet_operation():
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.9))
    titles = ["(a) $V_{GS}=0$, small $V_{DS}$:\nthin depletion, channel open",
              "(b) $V_{GS}<0$:\ndepletion widens, channel narrows",
              "(c) $V_{DS}=V_P$ ($V_{GS}=0$):\nregions touch near drain = pinch-off"]
    for k, ax in enumerate(axs):
        ax.set_xlim(0, 4); ax.set_ylim(-0.6, 5.2); ax.axis("off"); ax.set_aspect("equal")
        ax.add_patch(Rectangle((1.0, 0.5), 2.0, 4.0, fc="#dce9fb", ec=INK, lw=1.4))
        ax.text(2.0, 2.5, "n", fontsize=13, ha="center", color=BLUE, weight="bold")
        for side in (0, 1):
            x = 0.6 if side == 0 else 3.0
            ax.add_patch(Rectangle((x, 1.5), 0.4, 2.0, fc="#f6d6d6", ec=INK, lw=1.2))
            ax.text(x + 0.2, 2.5, "p", fontsize=11, ha="center", color=RED, weight="bold")
            sgn = 1 if side == 0 else -1
            x0 = 1.0 if side == 0 else 3.0
            if k == 0:
                w_bot, w_top = 0.12, 0.2
            elif k == 1:
                w_bot, w_top = 0.42, 0.5
            else:
                w_bot, w_top = 0.25, 1.0
            pts = [(x0, 1.5), (x0 + sgn * w_bot, 1.5), (x0 + sgn * w_top, 3.5), (x0, 3.5)]
            ax.add_patch(Polygon(pts, fc="#f3e7b5", ec=ORANGE, lw=1.0, alpha=0.95))
        ax.plot([2.0, 2.0], [4.5, 5.0], color=INK, lw=1.6); ax.text(2.0, 5.1, "D", ha="center", fontsize=10)
        ax.plot([2.0, 2.0], [0.0, 0.5], color=INK, lw=1.6); ax.text(2.0, -0.45, "S", ha="center", fontsize=10)
        ax.plot([0.2, 0.6], [2.5, 2.5], color=INK, lw=1.6); ax.text(0.05, 2.5, "G", ha="right", va="center", fontsize=10)
        ax.annotate("", xy=(2.0, 4.2), xytext=(2.0, 0.8), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6))
        ax.text(2.0, -1.4, titles[k], ha="center", fontsize=8.6)
        if k == 2:
            ax.plot([2.0], [3.45], "o", color=RED, ms=5)
    fig.text(0.5, 0.97, "yellow = depletion region (no free carriers); green arrow = electron flow S → D", ha="center", fontsize=9, color=GRAY)
    save(fig, "p_jfet_operation")


def jfet_char():
    idss, vp = 12.0, -5.0
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={"width_ratios": [1, 1.35]})
    v = np.linspace(vp, 0, 200)
    a1.plot(v, shockley(v, idss, vp), color=BLUE)
    for vg in (0, -1, -2, -3, -4):
        idd = idss * (1 - vg / vp) ** 2
        a1.plot([vg], [idd], "o", color=ORANGE, ms=5); a1.text(vg - 0.12, idd + 0.45, f"{idd:.2f}", fontsize=8, ha="right")
    a1.set_xlabel("$V_{GS}$ (V)"); a1.set_ylabel("$I_D$ (mA)"); a1.set_title("Transfer characteristic", fontsize=10)
    a1.set_xlim(-5.4, 0.4); a1.set_ylim(0, 13.5); a1.axvline(0, color=INK, lw=0.8)
    a1.annotate("$V_P=V_{GS(off)}=-5$ V", xy=(-5, 0), xytext=(-4.9, 4), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=GRAY))
    a1.annotate("$I_{DSS}=12$ mA", xy=(0, 12), xytext=(-2.6, 12.4), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=GRAY))
    vds = np.linspace(0, 15, 300)
    for vg, col in zip((0, -1, -2, -3, -4), (BLUE, TEAL, GREEN, ORANGE, PURPLE)):
        isat = idss * (1 - vg / vp) ** 2
        vsat = vg - vp
        idd = np.where(vds < vsat, isat * (2 * vds / vsat - (vds / vsat) ** 2), isat * (1 + 0.006 * (vds - vsat)))
        a2.plot(vds, idd, color=col, lw=1.8); a2.text(15.2, idd[-1], f"$V_{{GS}}={vg}$ V", fontsize=8, va="center")
    vv = np.linspace(0, 5, 100); a2.plot(vv, idss * (vv / 5) ** 2, ls="--", color=GRAY, lw=1.2)
    a2.text(1.0, 9.5, "ohmic\nregion", fontsize=8.5, color=GRAY); a2.text(8, 13.3, "saturation (constant-current) region", fontsize=8.5, color=GRAY)
    a2.text(4.2, 1.2, "pinch-off locus\n$V_{DS}=V_{GS}-V_P$", fontsize=8, color=GRAY)
    a2.set_xlabel("$V_{DS}$ (V)"); a2.set_ylabel("$I_D$ (mA)"); a2.set_title("Drain (output) characteristics", fontsize=10)
    a2.set_xlim(0, 18.5); a2.set_ylim(0, 14.5)
    save(fig, "p_jfet_char")


def shockley_4pt():
    idss, vp = 8.0, -6.0
    fig, ax = new(5.6, 3.7)
    v = np.linspace(vp, 0, 200); ax.plot(v, shockley(v, idss, vp), color=BLUE)
    pts = [(0, idss, "① $V_{GS}=0$: $I_{DSS}$"), (0.3 * vp, idss / 2, "④ $0.3V_P$: $I_{DSS}/2$"),
           (vp / 2, idss / 4, "③ $V_P/2$: $I_{DSS}/4$"), (vp, 0, "② $V_P$: 0")]
    for x, y, lab in pts:
        ax.plot([x], [y], "o", color=ORANGE, ms=7, zorder=5)
        ax.plot([x, x], [0, y], ls=":", color=GRAY, lw=1); ax.plot([x, 0], [y, y], ls=":", color=GRAY, lw=1)
        ax.text(x - 0.15, y + 0.35, lab, fontsize=8.5, ha="right" if x < -1 else "left")
    ax.set_xlim(-7.4, 0.6); ax.set_ylim(0, 9.3); ax.axvline(0, color=INK, lw=0.8)
    ax.set_xlabel("$V_{GS}$ (V)   (example: $V_P=-6$ V)"); ax.set_ylabel("$I_D$ (mA)   ($I_{DSS}=8$ mA)")
    save(fig, "p_shockley4")


def _bias_panel(ax, idss, vp, title, lines, xmin=None, xmax=1.0, ymax=None):
    xmin = xmin if xmin is not None else vp * 1.1
    v = np.linspace(vp, xmax, 300)
    ax.plot(v, shockley(v, idss, vp) if xmax <= 0 else idss * (1 - v / vp) ** 2 * (v >= vp), color=BLUE, label="device (Shockley)")
    for kind, val, col, lab in lines:
        if kind == "vertical":
            ax.axvline(val, color=col, lw=1.8, label=lab)
            q = (val, float(idss * (1 - val / vp) ** 2))
        else:
            rs, vg = val
            idq, vgsq = solve_self(idss, vp, rs, vg)
            ids = np.linspace(0, (ymax or idss * 1.2), 50)
            ax.plot(vg - ids * rs, ids, color=col, lw=1.8, label=lab)
            q = (vgsq, idq)
        ax.plot(*q, "o", color=RED, ms=7, zorder=6)
        ax.annotate(f"Q: {q[1]:.2f} mA, {q[0]:.2f} V", xy=q, xytext=(q[0] + 0.15 * abs(vp), q[1] + 0.12 * idss), fontsize=8.5,
                    arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    ax.axvline(0, color=INK, lw=0.8); ax.set_xlim(xmin, xmax); ax.set_ylim(0, ymax or idss * 1.15)
    ax.set_xlabel("$V_{GS}$ (V)"); ax.set_ylabel("$I_D$ (mA)"); ax.set_title(title, fontsize=9.5); ax.legend(loc="upper left", fontsize=7.5)


def fet_bias_q():
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    _bias_panel(axs[0], 10, -8, "Fixed bias: $V_{GG}=2$ V, $I_{DSS}=10$ mA, $V_P=-8$ V",
                [("vertical", -2, GREEN, "network: $V_{GS}=-V_{GG}$")], xmin=-8.8, xmax=0.5)
    _bias_panel(axs[1], 8, -6, "Self bias: $R_S=1$ kΩ, $I_{DSS}=8$ mA, $V_P=-6$ V",
                [("line", (1.0, 0.0), GREEN, "network: $V_{GS}=-I_DR_S$")], xmin=-6.6, xmax=0.5)
    _bias_panel(axs[2], 8, -4, "Divider bias: $V_G=1.82$ V, $R_S=1.5$ kΩ, $V_P=-4$ V",
                [("line", (1.5, 1.82), GREEN, "network: $V_{GS}=V_G-I_DR_S$")], xmin=-4.4, xmax=2.2)
    save(fig, "p_fet_bias_q")


def rs_effect():
    fig, ax = new(5.8, 3.8)
    _bias_panel(ax, 8, -6, "Same JFET, three values of $R_S$",
                [("line", (0.1, 0), ORANGE, "$R_S=100\\ \\Omega$"), ("line", (1.0, 0), GREEN, "$R_S=1$ kΩ"),
                 ("line", (10.0, 0), PURPLE, "$R_S=10$ kΩ")], xmin=-6.6, xmax=0.5, ymax=9.5)
    save(fig, "p_rs_effect")


def mos_char():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8))
    # D-MOSFET transfer (Idss 8, Vp -6), extends to +1 V
    ax = axs[0]; idss, vp = 8.0, -6.0
    v = np.linspace(vp, 1.0, 200); ax.plot(v, idss * (1 - v / vp) ** 2, color=BLUE, label="D-MOSFET ($I_{DSS}=8$ mA, $V_P=-6$ V)")
    ax.fill_between(v, 0, idss * (1 - v / vp) ** 2, where=v <= 0, color=BLUE, alpha=0.07)
    ax.fill_between(v, 0, idss * (1 - v / vp) ** 2, where=v >= 0, color=GREEN, alpha=0.12)
    ax.text(-4.4, 6.5, "depletion\nmode ($V_{GS}<0$)", fontsize=8.5, color=BLUE); ax.text(0.1, 2.0, "enhance-\nment\nmode", fontsize=8.5, color=GREEN)
    for x in (-3, -1.8, 0, 1):
        y = idss * (1 - x / vp) ** 2; ax.plot([x], [y], "o", color=ORANGE, ms=5); ax.text(x - 0.1, y + 0.35, f"{y:.1f}", fontsize=8, ha="right")
    # E-MOSFET (VT 2, k 0.278)
    vt, k = 2.0, 0.278
    v2 = np.linspace(vt, 8, 100)
    ax.set_xlabel("$V_{GS}$ (V)"); ax.set_ylabel("$I_D$ (mA)"); ax.axvline(0, color=INK, lw=0.8); ax.set_xlim(-6.6, 1.6); ax.set_ylim(0, 12)
    ax.set_title("D-MOSFET transfer curve: works on both sides of 0 V", fontsize=9.5)
    ax = axs[1]
    vv = np.linspace(0, 8.4, 200)
    ax.plot(vv, np.where(vv > vt, k * (vv - vt) ** 2, 0), color=PURPLE)
    for x in (3, 4, 5, 6, 7, 8):
        y = k * (x - vt) ** 2; ax.plot([x], [y], "o", color=ORANGE, ms=5); ax.text(x - 0.12, y + 0.3, f"{y:.2f}", fontsize=8, ha="right")
    ax.annotate("$V_T=2$ V: no channel below this", xy=(2, 0), xytext=(0.3, 4.5), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=GRAY))
    ax.text(4.2, 9.5, "$I_D=k(V_{GS}-V_T)^2$\n$k=\\frac{10\\,\\mathrm{mA}}{(8-2)^2}=0.278$ mA/V²", fontsize=8.8)
    ax.set_xlabel("$V_{GS}$ (V)"); ax.set_ylabel("$I_D$ (mA)"); ax.set_xlim(0, 8.6); ax.set_ylim(0, 11.5)
    ax.set_title("E-MOSFET transfer curve: only positive $V_{GS}$ (n-channel)", fontsize=9.5)
    save(fig, "p_mos_char")


def mos_drain():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.7))
    vds = np.linspace(0, 20, 300)
    def curves(ax, vgs_list, f_sat, vth_like, cols):
        for vg, col in zip(vgs_list, cols):
            isat = f_sat(vg)
            if isat <= 0:
                continue
            vsat = vg - vth_like
            idd = np.where(vds < vsat, isat * (2 * vds / vsat - (vds / vsat) ** 2), isat)
            ax.plot(vds, idd, color=col, lw=1.7); ax.text(20.3, isat, f"{vg:+g} V", fontsize=8, va="center")
    cols = [GREEN, BLUE, TEAL, ORANGE, PURPLE, RED, GRAY]
    curves(axs[0], [1, 0, -1, -2, -3, -4, -5], lambda v: 8 * (1 - v / -6) ** 2, -6, cols)
    axs[0].set_title("D-MOSFET drain curves ($V_{GS}$ from +1 V to −5 V)", fontsize=9.5)
    curves(axs[1], [8, 7, 6, 5, 4, 3], lambda v: 0.278 * (v - 2) ** 2, 2, cols)
    axs[1].set_title("E-MOSFET drain curves ($V_{GS}$ from +3 V to +8 V)", fontsize=9.5)
    for ax in axs:
        ax.set_xlabel("$V_{DS}$ (V)"); ax.set_ylabel("$I_D$ (mA)"); ax.set_xlim(0, 23)
    axs[0].set_ylim(0, 12); axs[1].set_ylim(0, 11)
    save(fig, "p_mos_drain")


def mos_bias_q():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8))
    _bias_panel(axs[0], 6, -3, "D-MOSFET divider: $V_G=1.5$ V, $R_S=750\\ \\Omega$, $I_{DSS}=6$ mA, $V_P=-3$ V",
                [("line", (0.75, 1.5), GREEN, "network: $V_{GS}=1.5-0.75I_D$")], xmin=-3.4, xmax=1.8, ymax=11)
    ax = axs[1]; vt, k, vdd, rd = 3.0, 0.24, 12.0, 2.0
    v = np.linspace(0, 12, 300); ax.plot(v, np.where(v > vt, k * (v - vt) ** 2, 0), color=PURPLE, label="device: $0.24(V_{GS}-3)^2$")
    ids = np.linspace(0, 6, 50); ax.plot(vdd - ids * rd, ids, color=GREEN, label="network: $V_{GS}=V_{DD}-I_DR_D$")
    best = min(((abs(k * (vdd - i * rd - vt) ** 2 - i), i) for i in np.linspace(0, 6, 60001) if vdd - i * rd > vt))
    idq = best[1]; vq = vdd - idq * rd
    ax.plot(vq, idq, "o", color=RED, ms=7); ax.annotate(f"Q: {idq:.2f} mA, {vq:.2f} V", xy=(vq, idq), xytext=(vq + 1.2, idq + 1.6), color=RED, fontsize=8.5,
                                                        arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlim(0, 12.5); ax.set_ylim(0, 8); ax.set_xlabel("$V_{GS}=V_{DS}$ (V)"); ax.set_ylabel("$I_D$ (mA)"); ax.legend(loc="upper left", fontsize=7.5)
    ax.set_title("E-MOSFET feedback bias: $V_{DD}=12$ V, $R_D=2$ kΩ, $V_T=3$ V", fontsize=9.5)
    save(fig, "p_mos_bias_q")


def cmos_vtc():
    fig, ax = new(4.6, 3.3)
    vi = np.linspace(0, 5, 300)
    vo = 5 / (1 + np.exp((vi - 2.5) * 6))
    ax.plot(vi, vo, color=BLUE)
    ax.text(0.2, 4.4, "$V_i$ low → p-MOS ON,\nn-MOS OFF → $V_o=5$ V", fontsize=8.2)
    ax.text(2.8, 0.5, "$V_i$ high → n-MOS ON,\np-MOS OFF → $V_o≈0$", fontsize=8.2)
    ax.set_xlabel("$V_i$ (V)"); ax.set_ylabel("$V_o$ (V)"); ax.set_xlim(0, 5.2); ax.set_ylim(-0.2, 5.6)
    save(fig, "p_cmos_vtc")


# ---------------------------------------------------------------- BJT small-signal / stability / frequency
def linearize():
    fig, ax = new(5.4, 3.6)
    vt, is_ = 0.026, 1e-14
    v = np.linspace(0.6, 0.72, 300); i = is_ * np.exp(v / vt) * 1e3
    ax.plot(v, i, color=BLUE, label="$i_C=I_Se^{v_{BE}/V_T}$")
    vq = 0.69; iq = is_ * math.exp(vq / vt) * 1e3; gm = iq / vt
    vv = np.linspace(0.665, 0.715, 10); ax.plot(vv, iq + gm * (vv - vq), color=ORANGE, ls="--", label="tangent: slope $g_m=I_C/V_T$")
    ax.plot(vq, iq, "o", color=RED, ms=7); ax.text(vq - 0.002, iq + 0.25, "Q", color=RED, ha="right")
    ax.axvspan(vq - 0.005, vq + 0.005, color=GREEN, alpha=0.12); ax.text(vq + 0.006, 0.3, "small $v_{be}$\n(≪ 26 mV)", fontsize=8.2, color=GREEN)
    ax.set_xlabel("$v_{BE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); ax.set_xlim(0.6, 0.72); ax.set_ylim(0, 6.5); ax.legend(loc="upper left", fontsize=8)
    save(fig, "p_linearize")


def stability_s():
    fig, ax = new(5.6, 3.6)
    r = np.linspace(0, 60, 300)
    for beta, col in ((50, BLUE), (100, ORANGE), (200, PURPLE)):
        S = (1 + beta) * (1 + r) / (1 + beta + r)
        ax.plot(r, S, color=col, label=f"β = {beta}")
    ax.axhline(1, color=GRAY, ls=":", lw=1); ax.text(45, 3, "ideal S = 1", fontsize=8.5, color=GRAY)
    ax.set_xlabel("$R_B/R_E$  (or $R_{Th}/R_E$)"); ax.set_ylabel("stability factor S"); ax.set_xlim(0, 60); ax.set_ylim(0, 60)
    ax.text(12, 50, "smaller $R_B/R_E$ ⇒ smaller S ⇒ more stable", fontsize=8.5)
    ax.legend(loc="lower right", fontsize=8)
    save(fig, "p_stability_s")


def bode():
    fig, ax = new(6.2, 3.4)
    f = np.logspace(0, 7, 600); fl, fh, a = 100.0, 200e3, 100.0
    g = a / np.sqrt(1 + (fl / f) ** 2) / np.sqrt(1 + (f / fh) ** 2)
    db = 20 * np.log10(g)
    ax.semilogx(f, db, color=BLUE)
    ax.axhline(40, color=GRAY, ls=":", lw=1); ax.axhline(37, color=RED, ls="--", lw=1)
    ax.text(1.5, 37.6, "−3 dB (gain × 0.707, half power)", fontsize=8.2, color=RED)
    for x, lab in ((fl, "$f_L$"), (fh, "$f_H$")):
        ax.axvline(x, color=ORANGE, ls="--", lw=1); ax.text(x, 18, lab, ha="center", fontsize=10, color=ORANGE, backgroundcolor="white")
    ax.annotate("", xy=(fh, 30), xytext=(fl, 30), arrowprops=dict(arrowstyle="<|-|>", color=GREEN)); ax.text(4e3, 31, "bandwidth BW = $f_H-f_L$", ha="center", fontsize=8.5, color=GREEN)
    ax.text(3, 24, "coupling & bypass\ncapacitors\n(low-freq. roll-off)", fontsize=7.8, color=GRAY)
    ax.text(1.2e6, 24, "internal & Miller\ncapacitances\n(high-freq. roll-off)", fontsize=7.8, color=GRAY)
    ax.set_xlabel("frequency $f$ (Hz, log scale)"); ax.set_ylabel("gain (dB)"); ax.set_ylim(10, 45)
    save(fig, "p_bode")


def hfe_freq():
    fig, ax = new(5.8, 3.4)
    f = np.logspace(3, 9, 400); h0, fb = 100.0, 1e6
    g = h0 / np.sqrt(1 + (f / fb) ** 2)
    ax.loglog(f, g, color=BLUE)
    ax.axhline(h0 / math.sqrt(2), color=GRAY, ls=":", lw=1); ax.axhline(1, color=GRAY, ls=":", lw=1)
    ax.axvline(fb, color=ORANGE, ls="--", lw=1); ax.text(fb, 300, "$f_\\beta$", ha="center", color=ORANGE, fontsize=10)
    ax.axvline(h0 * fb, color=RED, ls="--", lw=1); ax.text(h0 * fb, 300, "$f_T\\approx h_{fe}f_\\beta$", ha="center", color=RED, fontsize=10)
    ax.text(2e3, 40, "$|h_{fe}|$ (short-circuit CE current gain)", fontsize=8.5)
    ax.set_ylim(0.3, 400); ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("$|h_{fe}|$")
    save(fig, "p_hfe_freq")


def cb_lab_char():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
    v = np.linspace(0, 0.8, 200)
    for vcb, col, sh in ((0, BLUE, 0.0), (25, ORANGE, -0.04)):
        i = 0.02 * np.exp((v - sh - 0.45) / 0.032)
        a1.plot(v, i, color=col, label=f"$V_{{CB}}$ = {vcb} V")
    a1.set_ylim(0, 25); a1.set_xlim(0, 0.8)
    a1.set_xlabel("$V_{EB}$ (V)"); a1.set_ylabel("$I_E$ (mA)"); a1.set_title("CB input characteristics", fontsize=9.5); a1.legend(fontsize=8)
    vc = np.linspace(-0.6, 25, 300)
    for ie, col in ((5, BLUE), (10, ORANGE), (15, GREEN)):
        ic = np.where(vc < 0, ie * 0.99 * np.clip((vc + 0.6) / 0.6, 0, 1) ** 1.5, ie * 0.99 * (1 + 0.0008 * vc))
        a2.plot(vc, ic, color=col); a2.text(25.3, ic[-1], f"$I_E$ = {ie} mA", fontsize=8, va="center")
    a2.axvline(0, color=INK, lw=0.8)
    a2.text(1, 17.5, "active region: $I_C≈I_E$, almost flat", fontsize=8.2, color=GRAY)
    a2.text(-0.55, 2, "satur-\nation", fontsize=7.5, color=GRAY)
    a2.set_xlabel("$V_{CB}$ (V)"); a2.set_ylabel("$I_C$ (mA)"); a2.set_title("CB output characteristics", fontsize=9.5); a2.set_xlim(-1, 30); a2.set_ylim(0, 19)
    save(fig, "p_cb_char")


def theta_ladder():
    fig, ax = new(7.2, 2.2)
    ax.set_xlim(0, 10); ax.set_ylim(0, 2.2); ax.axis("off")
    nodes = [(0.6, "$T_j$\njunction"), (3.6, "$T_C$\ncase"), (6.6, "$T_S$\nheat sink"), (9.4, "$T_A$\nair")]
    for x, lab in nodes:
        ax.plot(x, 1.2, "o", color=INK, ms=7); ax.text(x, 0.35, lab, ha="center", fontsize=8.8)
    for (x1, _), (x2, _), lab in zip(nodes[:-1], nodes[1:], ("$\\theta_{jC}$", "$\\theta_{CS}$", "$\\theta_{SA}$")):
        xs = np.linspace(x1 + 0.7, x2 - 0.7, 13); ys = 1.2 + 0.18 * np.array([0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, 0])
        ax.plot([x1, x1 + 0.7], [1.2, 1.2], color=INK, lw=1.6); ax.plot(xs, ys, color=INK, lw=1.6); ax.plot([x2 - 0.7, x2], [1.2, 1.2], color=INK, lw=1.6)
        ax.text((x1 + x2) / 2, 1.65, lab, ha="center", fontsize=10)
    ax.annotate("", xy=(9.2, 2.05), xytext=(0.8, 2.05), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5)); ax.text(5, 2.13, "heat flow $P_D$", ha="center", fontsize=8.8, color=RED, va="bottom")
    save(fig, "p_theta_ladder")


def thermal_loop():
    fig, ax = new(5.4, 2.8)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    items = [(5, 4.4, "$I_C$ rises"), (8.6, 2.5, "$P_C=V_{CE}I_C$\nrises"), (5, 0.6, "junction\ntemperature $T_j$ rises"), (1.4, 2.5, "$I_{CO}$ rises\n(doubles per 10 °C)")]
    for x, y, t in items:
        ax.add_patch(FancyBboxPatch((x - 1.3, y - 0.45), 2.6, 0.9, boxstyle="round,pad=0.1", fc="#fdecea", ec=RED, lw=1.2))
        ax.text(x, y, t, ha="center", va="center", fontsize=8.5)
    for (x1, y1), (x2, y2) in (((6.3, 4.2), (8.0, 3.0)), ((8.0, 2.0), (6.3, 0.8)), ((3.7, 0.8), (2.0, 2.0)), ((2.0, 3.0), (3.7, 4.2))):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
    ax.text(5, 2.5, "THERMAL\nRUNAWAY\nloop", ha="center", va="center", fontsize=9, weight="bold", color=RED)
    save(fig, "p_thermal_loop")


def lab_ripple_bars():
    fig, ax = new(5.6, 3.2)
    labels = ["HWR\nno C", "FWR\nno C", "HWR\n100 µF", "HWR\n470 µF", "FWR\n100 µF", "FWR\n470 µF"]
    vals = [1.21, 0.482, 1 / (2 * math.sqrt(3) * 50 * 100e-6 * 1000), 1 / (2 * math.sqrt(3) * 50 * 470e-6 * 1000),
            1 / (4 * math.sqrt(3) * 50 * 100e-6 * 1000), 1 / (4 * math.sqrt(3) * 50 * 470e-6 * 1000)]
    b = ax.bar(labels, vals, color=[RED, ORANGE, BLUE, BLUE, GREEN, GREEN])
    for r, v in zip(b, vals):
        ax.text(r.get_x() + r.get_width() / 2, v + 0.02, f"{v:.3f}", ha="center", fontsize=8.5)
    ax.set_ylabel("ripple factor γ"); ax.set_title("Theoretical ripple factor in the lab ($R_L=1$ kΩ, 50 Hz)", fontsize=9.5); ax.set_ylim(0, 1.4)
    save(fig, "p_lab_ripple")


def run_all():
    jfet_operation(); jfet_char(); shockley_4pt(); fet_bias_q(); rs_effect(); mos_char(); mos_drain(); mos_bias_q(); cmos_vtc()
    linearize(); stability_s(); bode(); hfe_freq(); cb_lab_char(); theta_ladder(); thermal_loop(); lab_ripple_bars()


if __name__ == "__main__":
    run_all(); print("ok")
