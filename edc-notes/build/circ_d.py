"""Circuits D: h-parameter equivalents, hybrid-pi, stability/compensation, Darlington, current mirror,
FET/MOSFET bias and ac models, CMOS, frequency response, lab benches (CB/CE, rectifier lab)."""
from ckt import *
import ckt as _ckt
from circ_b import rail
from circ_c import shunt


class CktD(_ckt.Ckt):
    """labels on vertical elements are aligned away from the element instead of centred"""
    def _label(self, p, u, n, L, label, side, off=0.42, size=11):
        if not label:
            return
        t = off if side == "up" or side == "left" else -off
        x, y = self._g(p, u, n, L / 2, t)
        if abs(u[0]) < 0.3:
            ex = self._g(p, u, n, L / 2, 0)[0]
            x = ex + (0.32 if x > ex else -0.32) + (0.12 if off > 0.6 and x > ex else -0.12 if off > 0.6 else 0)
            self.text(x, y, label, size=size, ha="left" if x > ex else "right")
        else:
            self.text(x, y, label, size=size)


Ckt = CktD


# ======================================================================== h-parameter equivalents
def _io(c, top, bot, x0, x1, vo=True, vi=True):
    if vi:
        c.term(x0, top, "$V_i$", "left"); c.term(x0, bot, None)
    c.wire((x0, bot), (x1, bot))
    if vo:
        c.term(x1, top, "$V_o$", "right"); c.term(x1, bot, None)


def h_fixed():
    c = Ckt(12.5, 5.0)
    top, bot = 3.8, 0.8
    c.wire((0.3, top), (11.0, top)); _io(c, top, bot, 0.3, 11.0)
    shunt(c, "R", 1.7, top, bot, "$R_B$"); shunt(c, "R", 3.3, top, bot, "$h_{ie}$")
    shunt(c, "I", 5.4, top, bot, "$h_{fe}I_b$"); shunt(c, "R", 7.3, top, bot, "$1/h_{oe}$"); shunt(c, "R", 9.2, top, bot, "$R_C$")
    c.arrow((2.5, 4.25), (3.1, 4.25), ms=9); c.text(2.8, 4.6, "$I_b$", size=10)
    c.arrow((0.75, 3.35), (1.35, 3.35), ms=9); c.text(1.05, 3.0, "$Z_i$", size=10)
    c.arrow((10.7, 3.35), (10.1, 3.35), ms=9); c.text(10.4, 3.0, "$Z_o$", size=10)
    c.save("c_h_fixed")


def h_unbypassed(divider=False):
    c = Ckt(12.5, 5.8)
    top, bot = 4.5, 0.6
    c.wire((0.3, top), (4.0, top)); c.wire((6.2, top), (11.0, top)); _io(c, top, bot, 0.3, 11.0)
    x = 1.5
    if divider:
        shunt(c, "R", 1.4, top, bot, "$R_1$"); shunt(c, "R", 2.6, top, bot, "$R_2$"); x = 2.6
    else:
        shunt(c, "R", 1.7, top, bot, "$R_B$")
    c.res((4.0, top), (4.0, 2.6), "$h_{ie}$", side="down"); c.dot(4.0, top); c.dot(4.0, 2.6)
    c.res((4.0, 2.6), (4.0, bot), "$R_E$", side="down"); c.dot(4.0, bot)
    c.isrc((6.2, top), (6.2, 2.6), "$h_{fe}I_b$", side="up", dependent=True); c.dot(6.2, top); c.wire((6.2, 2.6), (4.0, 2.6))
    shunt(c, "R", 8.8, top, bot, "$R_C$")
    c.arrow((x + 0.6, 4.95), (3.7, 4.95), ms=9); c.text((x + 3.9) / 2 + 0.2, 5.3, "$I_b$", size=10)
    c.text(4.5, 1.75, "$I_e=(1+h_{fe})I_b$", size=9.5, ha="left")
    c.arrow((10.7, 4.0), (10.1, 4.0), ms=9); c.text(10.4, 3.6, "$Z_o$", size=10)
    c.save("c_h_vdiv_unbyp" if divider else "c_h_unbyp")


def h_follower():
    c = Ckt(12.5, 5.8)
    top, bot = 4.5, 0.6
    c.wire((0.3, top), (4.0, top)); _io(c, top, bot, 0.3, 11.0, vo=False)
    shunt(c, "R", 1.7, top, bot, "$R_B$")
    c.res((4.0, top), (4.0, 2.6), "$h_{ie}$", side="down"); c.dot(4.0, top); c.dot(4.0, 2.6)
    c.res((4.0, 2.6), (4.0, bot), "$R_E$", side="down"); c.dot(4.0, bot)
    c.isrc((6.6, bot), (6.6, 2.6), "$h_{fe}I_b$", side="down", dependent=True); c.dot(6.6, bot)
    c.wire((6.6, 2.6), (4.0, 2.6)); c.wire((6.6, 2.6), (11.0, 2.6)); c.dot(6.6, 2.6)
    c.term(11.0, 2.6, "$V_o$", "right"); c.term(11.0, bot, None)
    c.text(7.4, 3.8, "collector is at ac ground", size=9.5, ha="left")
    c.arrow((2.6, 4.95), (3.7, 4.95), ms=9); c.text(3.15, 5.3, "$I_b$", size=10)
    c.save("c_h_follower")


def h_follower_out():
    """Thevenin view used for Zo and Av of the emitter follower (class 19-10-26 p.5)."""
    c = Ckt(9.5, 4.6)
    top, bot = 3.5, 0.8
    c.acsrc((0.9, bot), (0.9, top), "$V_i$", side="up")
    c.wire((0.9, top), (1.5, top)); c.res((1.5, top), (4.4, top), "$h_{ie}/h_{fe}$", side="up"); c.wire((4.4, top), (8.2, top))
    shunt(c, "R", 5.6, top, bot, "$R_E$"); c.wire((0.9, bot), (8.2, bot))
    c.term(8.2, top, "$V_o$", "right"); c.term(8.2, bot, None)
    c.arrow((7.6, 2.6), (6.6, 2.6), ms=9); c.text(7.1, 2.25, "$Z_o$", size=10)
    c.save("c_h_follower_out")


def h_collfb():
    c = Ckt(13.5, 5.0)
    top, bot = 3.8, 0.8
    c.wire((0.3, top), (12.0, top)); _io(c, top, bot, 0.3, 12.0)
    shunt(c, "R", 1.7, top, bot, "$R_{F1}$"); shunt(c, "R", 3.4, top, bot, "$h_{ie}$")
    shunt(c, "I", 5.5, top, bot, "$h_{fe}I_b$"); shunt(c, "R", 7.4, top, bot, "$1/h_{oe}$")
    shunt(c, "R", 9.1, top, bot, "$R_{F2}$"); shunt(c, "R", 10.7, top, bot, "$R_C$")
    c.save("c_h_collfb")


# ======================================================================== hybrid-pi
def giacoletto():
    c = Ckt(11.8, 6.4)
    bot, mid = 0.8, 3.0
    c.term(0.3, mid, "B", "left"); c.res((0.3, mid), (2.5, mid), "$r_{bb'}$", side="up")
    c.dot(2.6, mid); c.wire((2.5, mid), (4.5, mid)); c.text(2.6, mid + 0.35, "B′", size=10.5, ha="right")
    c.res((3.2, mid), (3.2, bot), "$r_{b'e}$", side="down"); c.dot(3.2, mid); c.dot(3.2, bot)
    c.cap((4.5, mid), (4.5, bot), "$C_e$", side="up"); c.dot(4.5, bot)
    c.plusminus(5.7, 2.5, 1.3); c.text(6.0, 1.9, "$V_{b'e}$", size=10, ha="left")
    # feedback branch
    c.wire((2.6, mid), (2.6, 4.6)); c.res((2.6, 4.6), (7.0, 4.6), "$r_{b'c}$", side="down")
    c.wire((2.6, 4.6), (2.6, 5.6)); c.cap((2.6, 5.6), (7.0, 5.6), "$C_c$", side="up"); c.wire((7.0, 5.6), (7.0, 4.6))
    c.wire((7.0, 4.6), (7.0, mid)); c.dot(7.0, mid)
    c.wire((7.0, mid), (11.2, mid)); c.term(11.2, mid, "C", "right")
    c.isrc((8.7, mid), (8.7, bot), "$g_mV_{b'e}$", side="down", dependent=True); c.dot(8.7, mid); c.dot(8.7, bot)
    c.res((10.0, mid), (10.0, bot), "$r_{ce}$", side="up"); c.dot(10.0, mid); c.dot(10.0, bot)
    c.wire((0.3, bot), (11.2, bot)); c.term(0.3, bot, "E", "left"); c.term(11.2, bot, "E", "right")
    c.save("c_giacoletto")


def pi_models():
    """low-frequency hybrid-pi (a) gm*v_pi version (b) beta*ib version, with ro"""
    c = Ckt(15.2, 4.8)
    top, bot = 3.6, 0.8
    for x0, src, nm in ((0.3, "$g_mv_\\pi$", "(a)  VCCS"), (8.4, "$\\beta i_b$", "(b)  CCCS")):
        c.term(x0, top, "B", "left"); c.term(x0, bot, "E", "left")
        c.wire((x0, top), (x0 + 6.4, top)); c.term(x0 + 6.4, top, "C", "right")
        c.wire((x0, bot), (x0 + 6.4, bot)); c.term(x0 + 6.4, bot, "E", "right")
        c.res((x0 + 1.4, top), (x0 + 1.4, bot), "$r_\\pi$", side="down"); c.dot(x0 + 1.4, top); c.dot(x0 + 1.4, bot)
        if "g_m" in src:
            c.plusminus(x0 + 1.95, 2.9, 1.5); c.text(x0 + 2.05, 2.2, "$v_\\pi$", size=9.5, ha="left")
        else:
            c.arrow((x0 + 0.6, 4.0), (x0 + 1.2, 4.0), ms=9); c.text(x0 + 0.9, 4.35, "$i_b$", size=10)
        c.wire((x0 + 1.6, top), (x0 + 2.7, top)) if False else None
        c.isrc((x0 + 4.0, top), (x0 + 4.0, bot), src, side="down", dependent=True); c.dot(x0 + 4.0, top); c.dot(x0 + 4.0, bot)
        c.res((x0 + 5.5, top), (x0 + 5.5, bot), "$r_o$", side="up"); c.dot(x0 + 5.5, top); c.dot(x0 + 5.5, bot)
        c.text(x0 + 3.2, 0.05, nm, size=10, weight="bold")
    c.save("c_pi_models")


def t_model():
    c = Ckt(11, 6.2)
    for x0, src, nm in ((1.6, "$g_mv_\\pi$", "(a)"), (7.2, "$\\alpha i$", "(b)")):
        c.term(x0, 5.6, "C", "up"); c.term(x0, 0.4, "E", "down")
        c.isrc((x0, 5.6), (x0, 3.6), src, side="up", dependent=True)
        c.dot(x0, 3.4); c.wire((x0, 3.6), (x0, 3.4))
        c.res((x0, 3.4), (x0, 0.4), "$r_e$", side="down")
        c.wire((x0 - 1.4, 3.4), (x0, 3.4)); c.term(x0 - 1.4, 3.4, "B", "left")
        c.res((x0 + 1.6, 5.6), (x0 + 1.6, 0.4), "$r_o$", side="down"); c.wire((x0, 5.6), (x0 + 1.6, 5.6)); c.wire((x0, 0.4), (x0 + 1.6, 0.4))
        if "alpha" in src:
            c.arrow((x0 + 0.4, 2.4), (x0 + 0.4, 1.6), ms=9); c.text(x0 + 0.65, 2.0, "$i$", size=10, ha="left")
        else:
            c.plusminus(x0 + 0.35, 3.0, 0.9); c.text(x0 + 0.6, 1.95, "$v_\\pi$", size=9.5, ha="left")
        c.text(x0 + 0.6, 6.15, nm, size=10, weight="bold")
    c.save("c_t_model")


def sedra_75():
    """Sedra & Smith Ex 7.5: amplifier and its hybrid-pi equivalent."""
    c = Ckt(15.4, 6.4)
    # left: amplifier
    t = c.bjt(3.6, 2.6, "npn")
    rail(c, t["C"][0], t["C"][0], 5.8, "+10 V")
    c.res((t["C"][0], 5.8), t["C"], "3 kΩ", side="down"); c.dot(*t["C"]); c.wire(t["C"], (5.2, t["C"][1])); c.term(5.2, t["C"][1], "$v_o$", "right")
    c.res((0.9, 2.6), t["B"], "$R_{BB}$=100 k", side="up")
    c.acsrc((0.4, 0.6), (0.4, 1.7), None); c.text(0.4, 0.15, "$v_i$", size=10)
    c.battery((0.4, 1.7), (0.4, 2.6), None); c.text(-0.05, 2.15, "3 V", size=9, ha="right") if False else c.text(0.0, 2.2, "$V_{BB}$", size=9, ha="right")
    c.wire((0.4, 2.6), (0.9, 2.6)); c.wire(t["E"], (t["E"][0], 0.6)); c.wire((0.4, 0.6), (t["E"][0], 0.6)); c.ground(2.2, 0.6)
    # right: small-signal
    top, bot = 4.0, 1.2
    c.acsrc((7.0, bot), (7.0, top), "$v_i$", side="up")
    c.res((7.0, top), (9.2, top), "100 kΩ", side="up"); c.wire((9.2, top), (9.6, top))
    c.res((9.6, top), (9.6, bot), "$r_\\pi$", side="down"); c.dot(9.6, top); c.dot(9.6, bot)
    c.isrc((11.4, top), (11.4, bot), "$g_mv_{be}$", side="up", dependent=True)
    c.res((13.8, top), (13.8, bot), "3 kΩ", side="up"); c.wire((11.4, top), (14.9, top)); c.term(14.9, top, "$v_o$", "right")
    c.wire((7.0, bot), (13.8, bot)); c.dot(11.4, top); c.dot(11.4, bot); c.dot(13.8, top)
    c.plusminus(10.05, 3.5, 1.7); c.text(10.15, 2.6, "$v_{be}$", size=9, ha="left")
    c.save("c_sedra75")


# ======================================================================== stability & compensation
def comp_diode_emitter():
    c = Ckt(10, 7)
    t = c.bjt(5.0, 3.6, "npn")
    rail(c, t["C"][0], t["C"][0], 6.4)
    c.res((t["C"][0], 6.4), t["C"], "$R_C$", side="down"); c.dot(*t["C"]); c.wire(t["C"], (6.8, t["C"][1])); c.term(6.8, t["C"][1], "$V_o$", "right")
    c.res((1.2, 3.6), t["B"], "$R_B$", side="up"); c.battery((1.2, 0.4), (1.2, 3.6), "$V$", side="up")
    c.res(t["E"], (t["E"][0], 1.6), "$R_E$", side="down"); c.dot(t["E"][0], 1.6)
    c.diode((t["E"][0], 1.6), (t["E"][0], 0.4), "D", side="down"); c.wire((1.2, 0.4), (t["E"][0], 0.4)); c.ground(3.0, 0.4)
    c.wire((t["E"][0], 1.6), (7.4, 1.6)); c.res((7.4, 1.6), (9.2, 1.6), "$R_D$", side="up"); c.term(9.2, 1.6, "$+V_{DD}$", "right")
    c.text(6.0, 0.85, "$V_D$ falls 2.5 mV/°C,\nexactly like $V_{BE}$", size=9, ha="left")
    c.save("c_comp_diode_e")


def comp_ico_diode():
    c = Ckt(9, 7)
    t = c.bjt(5.4, 2.6, "npn")
    rail(c, 2.6, t["C"][0], 6.4)
    c.res((2.6, 6.4), (2.6, 2.6), "$R_1$", side="up"); c.dot(2.6, 2.6); c.wire((2.6, 2.6), t["B"])
    c.diode((2.6, 0.6), (2.6, 2.6), "D", side="up")  # anode at bottom: reverse biased (cathode at +)
    c.wire((2.6, 0.6), (t["E"][0], 0.6)); c.wire(t["E"], (t["E"][0], 0.6)); c.ground(4.0, 0.6)
    c.res((t["C"][0], 6.4), t["C"], "$R_C$", side="down")
    c.arrow((3.05, 3.9), (3.05, 3.3), ms=9); c.text(3.3, 3.6, "$I$", size=10, ha="left")
    c.arrow((2.0, 1.9), (2.0, 1.2), ms=9); c.text(1.8, 1.55, "$I_0$", size=10, ha="right")
    c.arrow((3.6, 2.85), (4.2, 2.85), ms=9); c.text(3.9, 3.2, "$I_B$", size=10)
    c.text(6.2, 1.2, "D reverse-biased:\nits leakage $I_0$ tracks $I_{CO}$", size=9, ha="left")
    c.save("c_comp_ico")


def comp_thermistor(sensistor=False):
    c = Ckt(10.5, 7.2)
    t = c.bjt(6.6, 3.3, "npn")
    rail(c, 4.0, t["C"][0], 6.6)
    if sensistor:
        c.pot((4.0, 6.6), (4.0, 3.3), "$R_T$ (PTC)", side="down")
        c.res((4.0, 3.3), (4.0, 0.5), "$R_2$", side="down")
    else:
        c.res((4.0, 6.6), (4.0, 3.3), "$R_1$", side="down")
        c.pot((4.0, 3.3), (4.0, 0.5), "$R_T$ (NTC)", side="down")
    c.dot(4.0, 3.3); c.wire((4.0, 3.3), t["B"])
    c.res((t["C"][0], 6.6), t["C"], "$R_C$", side="up")
    c.res(t["E"], (t["E"][0], 0.5), "$R_E$", side="up"); c.wire((4.0, 0.5), (t["E"][0], 0.5)); c.ground(5.4, 0.5)
    c.save("c_comp_sensistor" if sensistor else "c_comp_thermistor")


def zener_base_problem():
    """End Notes p.6: +10 V, 4 kΩ to base, 6 V zener at base, 200 Ω collector, 530 Ω emitter."""
    c = Ckt(9.5, 7.2)
    t = c.bjt(5.8, 3.6, "npn")
    rail(c, 3.3, t["C"][0], 6.6, "+10 V")
    c.res((3.3, 6.6), (3.3, 3.6), "4 kΩ", side="down"); c.dot(3.3, 3.6); c.wire((3.3, 3.6), t["B"])
    c.zener((3.3, 0.5), (3.3, 3.6), "6 V", side="down")
    c.res((t["C"][0], 6.6), t["C"], "200 Ω", side="up")
    c.res(t["E"], (t["E"][0], 0.5), "530 Ω", side="up"); c.wire((3.3, 0.5), (t["E"][0], 0.5)); c.ground(4.6, 0.5)
    c.arrow((5.7, 2.2), (5.7, 1.6), ms=9); c.text(5.5, 1.9, "$I_E$", size=10, ha="right")
    c.save("c_zener_base")


def collfb_problem():
    c = Ckt(8.5, 7.0)
    t = c.bjt(4.8, 2.6, "npn")
    rail(c, t["C"][0], t["C"][0], 6.4, "+9 V")
    c.res((t["C"][0], 6.4), (t["C"][0], 4.4), "0.5 kΩ", side="down"); c.dot(t["C"][0], 4.2)
    c.wire((t["C"][0], 4.4), t["C"]); c.wire((t["C"][0], 4.2), (2.4, 4.2)); c.res((2.4, 4.2), (2.4, 2.6), "$R_B$", side="up")
    c.wire((2.4, 2.6), t["B"]); c.dot(2.4, 2.6); c.wire(t["E"], (t["E"][0], 0.8)); c.ground(t["E"][0], 0.8)
    c.text(6.2, 2.6, "β = 115", size=10, ha="left")
    c.save("c_collfb_problem")


# ======================================================================== Darlington and current mirror
def darlington_pair():
    c = Ckt(6.5, 6.4)
    t1 = c.bjt(2.2, 3.9, "npn", label_b="B")
    t2 = c.bjt(3.6, 2.1, "npn")
    c.wire(t1["E"], (t1["E"][0], t2["B"][1]), t2["B"])
    c.wire(t1["C"], (t1["C"][0], 5.6), (t2["C"][0], 5.6), t2["C"]); c.dot(t2["C"][0], 5.6)
    c.wire((t2["C"][0], 5.6), (t2["C"][0], 6.0)); c.term(t2["C"][0], 6.0, "C", "up")
    c.wire(t2["E"], (t2["E"][0], 0.5)); c.term(t2["E"][0], 0.5, "E", "down")
    c.text(1.4, 4.9, "$Q_1$", size=10); c.text(4.6, 2.3, "$Q_2$", size=10)
    c.text(4.8, 4.2, "$\\beta_D=\\beta_1\\beta_2$", size=10, ha="left")
    c.save("c_darlington")


def darlington_selfbias(divider=False):
    c = Ckt(10, 7.4)
    t1 = c.bjt(4.4, 4.0, "npn"); t2 = c.bjt(5.8, 2.3, "npn")
    rail(c, 2.4, 7.6, 6.8)
    c.wire(t1["E"], (t1["E"][0], t2["B"][1]), t2["B"])
    c.wire(t1["C"], (t1["C"][0], 5.6), (t2["C"][0], 5.6)); c.dot(t2["C"][0], 5.6)
    c.wire((t2["C"][0], 5.6), t2["C"])
    c.res((7.6, 6.8), (7.6, 5.6), "$R_C$", side="down"); c.wire((7.6, 5.6), (t2["C"][0], 5.6))
    c.wire((7.6, 5.6), (8.6, 5.6)); c.term(8.6, 5.6, "$V_o$", "right")
    if divider:
        c.res((2.4, 6.8), (2.4, 4.0), "$R_1$", side="up"); c.res((2.4, 4.0), (2.4, 0.6), "$R_2$", side="up")
    else:
        c.res((2.4, 6.8), (2.4, 4.0), "$R_B$", side="up")
    c.dot(2.4, 4.0); c.wire((2.4, 4.0), t1["B"])
    c.res(t2["E"], (t2["E"][0], 0.6), "$R_E$", side="down"); c.ground(t2["E"][0], 0.6)
    if divider:
        c.wire((2.4, 0.6), (t2["E"][0], 0.6))
    c.text(3.2, 4.35, "$I_{B1}$", size=9.5); c.text(6.5, 0.95, "$I_{E2}$", size=9.5, ha="left")
    c.save("c_darl_vdiv" if divider else "c_darl_self")


def current_mirror():
    c = Ckt(9, 6.8)
    q1 = c.bjt(3.0, 2.4, "npn", mirror=True)
    q2 = c.bjt(6.0, 2.4, "npn")
    x1 = q1["C"][0]
    rail(c, x1, x1, 6.2)
    c.res((x1, 6.2), (x1, 4.6), "$R$", side="up"); c.wire((x1, 4.6), q1["C"])
    c.wire(q1["B"], q2["B"]); c.dot(4.5, 2.4)
    c.wire((x1, 3.9), (4.5, 3.9), (4.5, 2.4)); c.dot(x1, 3.9)
    c.wire(q1["E"], (q1["E"][0], 0.6)); c.wire(q2["E"], (q2["E"][0], 0.6)); c.wire((q1["E"][0], 0.6), (q2["E"][0], 0.6)); c.ground(4.5, 0.6)
    c.wire(q2["C"], (q2["C"][0], 4.6)); c.term(q2["C"][0], 4.6, "to load", "up")
    c.arrow((x1 - 0.35, 4.5), (x1 - 0.35, 4.0), ms=9); c.text(x1 - 0.55, 4.25, "$I_{REF}$", size=10, ha="right")
    c.arrow((q2["C"][0] + 0.4, 4.3), (q2["C"][0] + 0.4, 3.6), ms=9); c.text(q2["C"][0] + 0.65, 3.95, "$I_O\\approx I_{REF}$", size=10, ha="left")
    c.text(1.6, 1.3, "$Q_1$\n(diode-\nconnected)", size=9)
    c.text(7.3, 1.6, "$Q_2$", size=10)
    c.save("c_current_mirror")


# ======================================================================== FET bias circuits
def _drain(c, d, top, rd="$R_D$", out=True):
    c.res((d[0], top), d, rd, side="down")
    if out:
        y = d[1] + 0.4
        c.dot(d[0], y); c.wire((d[0], y), (d[0] + 0.7, y)); c.cap((d[0] + 0.7, y), (d[0] + 1.8, y), "$C_2$", side="up")
        c.wire((d[0] + 1.8, y), (d[0] + 2.5, y)); c.term(d[0] + 2.5, y, "$V_o$", "right")


def _gate_in(c, g, xg):
    c.term(0.3, g[1], "$V_i$", "left"); c.wire((0.3, g[1]), (0.8, g[1]))
    c.cap((0.8, g[1]), (1.9, g[1]), "$C_1$", side="up"); c.wire((1.9, g[1]), g); c.dot(xg, g[1])


def jfet_fixed():
    c = Ckt(11, 7.0)
    f = c.jfet(5.2, 3.4, "n", label_d="D", label_s="S", label_g=None)
    rail(c, f["D"][0], f["D"][0], 6.4, "$V_{DD}$")
    _drain(c, f["D"], 6.4)
    _gate_in(c, f["G"], 3.0)
    c.res((3.0, f["G"][1]), (3.0, 1.4), "$R_G$", side="up")
    c.battery((3.0, 1.4), (3.0, 0.4), None, plus_at_end=True); c.text(2.4, 0.9, "$V_{GG}$", size=10, ha="right")
    c.ground(3.0, 0.4); c.wire(f["S"], (f["S"][0], 0.9)); c.ground(f["S"][0], 0.9)
    c.text(3.35, 1.25, "−", size=10); c.text(3.35, 0.55, "+", size=10)
    c.save("c_jfet_fixed")


def jfet_self(bypass=False, name="c_jfet_self", dev="jfet"):
    c = Ckt(11, 7.2)
    if dev == "jfet":
        f = c.jfet(5.2, 3.6, "n", label_d="D", label_s="S")
    else:
        f = c.mosfet(5.2, 3.6, "n", dev, label_d="D", label_s="S")
    rail(c, f["D"][0], f["D"][0], 6.6, "$V_{DD}$")
    _drain(c, f["D"], 6.6)
    _gate_in(c, f["G"], 3.0)
    c.res((3.0, f["G"][1]), (3.0, 0.5), "$R_G$", side="up"); c.ground(3.0, 0.5)
    c.res(f["S"], (f["S"][0], 0.5), "$R_S$", side="down"); c.ground(f["S"][0], 0.5)
    if bypass:
        c.dot(f["S"][0], f["S"][1]); c.wire(f["S"], (7.0, f["S"][1])); c.cap((7.0, f["S"][1]), (7.0, 0.5), "$C_S$", side="down"); c.wire((7.0, 0.5), (f["S"][0], 0.5))
    c.arrow((f["S"][0] + 0.35, 2.2), (f["S"][0] + 0.35, 1.6), ms=9); c.text(f["S"][0] + 0.6, 1.9, "$I_D$", size=10, ha="left")
    c.save(name)


def fet_divider(name="c_jfet_vdiv", dev="jfet", bypass=True):
    c = Ckt(11, 7.4)
    if dev == "jfet":
        f = c.jfet(5.4, 3.6, "n", label_d="D", label_s="S")
    else:
        f = c.mosfet(5.4, 3.6, "n", dev, label_d="D", label_s="S")
    rail(c, 3.0, f["D"][0], 6.8, "$V_{DD}$")
    _drain(c, f["D"], 6.8)
    _gate_in(c, f["G"], 3.0)
    c.res((3.0, 6.8), (3.0, f["G"][1]), "$R_1$", side="up"); c.res((3.0, f["G"][1]), (3.0, 0.5), "$R_2$", side="up")
    c.res(f["S"], (f["S"][0], 0.5), "$R_S$", side="down"); c.wire((3.0, 0.5), (f["S"][0], 0.5)); c.ground(4.4, 0.5)
    if bypass:
        c.dot(f["S"][0], f["S"][1]); c.wire(f["S"], (7.2, f["S"][1])); c.cap((7.2, f["S"][1]), (7.2, 0.5), "$C_S$", side="down"); c.wire((7.2, 0.5), (f["S"][0], 0.5))
    c.text(2.55, f["G"][1] + 0.35, "$V_G$", size=10, ha="right")
    c.save(name)


def emos_feedback():
    c = Ckt(11, 7.0)
    f = c.mosfet(5.4, 3.2, "n", "enh", label_d="D", label_s="S")
    rail(c, f["D"][0], f["D"][0], 6.4, "$V_{DD}$")
    c.res((f["D"][0], 6.4), (f["D"][0], 4.8), "$R_D$", side="down"); c.wire((f["D"][0], 4.8), f["D"]); c.dot(f["D"][0], 4.6)
    c.wire((f["D"][0], 4.6), (3.0, 4.6)); c.res((3.0, 4.6), (3.0, f["G"][1]), "$R_G$", side="up")
    _gate_in(c, f["G"], 3.0)
    c.wire((f["D"][0], 4.6), (6.6, 4.6)); c.cap((6.6, 4.6), (7.7, 4.6), "$C_2$", side="up"); c.wire((7.7, 4.6), (8.5, 4.6)); c.term(8.5, 4.6, "$V_o$", "right")
    c.wire(f["S"], (f["S"][0], 1.0)); c.ground(f["S"][0], 1.0)
    c.text(6.5, 2.0, "$I_G=0$ ⇒ $V_{GS}=V_{DS}$", size=9, ha="left")
    c.save("c_emos_feedback")


def dmos_zero_bias():
    c = Ckt(7, 6.6)
    f = c.mosfet(3.4, 3.0, "n", "dep", label_d="D", label_s="S")
    rail(c, f["D"][0], f["D"][0], 6.0, "+20 V")
    c.res((f["D"][0], 6.0), f["D"], "1.5 kΩ", side="down")
    c.wire(f["G"], (f["G"][0], 1.0)); c.wire(f["S"], (f["S"][0], 1.0)); c.wire((f["G"][0], 1.0), (f["S"][0], 1.0)); c.ground(3.0, 1.0)
    c.text(4.9, 2.2, "$V_{GS}=0$", size=10, ha="left")
    c.save("c_dmos_zero")


def jfet_cg():
    c = Ckt(11, 6.6)
    f = c.jfet(5.6, 3.6, "n", label_d="D", label_s="S")
    rail(c, f["D"][0], f["D"][0], 6.2, "$+V_{DD}$")
    _drain(c, f["D"], 6.2)
    c.wire(f["G"], (f["G"][0], 2.75)); c.ground(f["G"][0], 2.75); c.text(f["G"][0] - 0.4, 2.6, "gate\ngrounded", size=8.5, ha="right")
    ys = 1.9
    c.dot(f["S"][0], ys); c.wire(f["S"], (f["S"][0], ys)); c.res((f["S"][0], ys), (f["S"][0], 0.4), "$R_S$", side="up")
    c.text(f["S"][0] + 0.35, 0.15, "$-V_{SS}$", size=10, ha="left")
    c.wire((f["S"][0], ys), (3.4, ys)); c.cap((3.4, ys), (2.2, ys), "$C_1$", side="down"); c.wire((2.2, ys), (0.6, ys)); c.term(0.6, ys, "$V_i$", "left")
    c.save("c_jfet_cg")


def source_follower():
    c = Ckt(11, 7.0)
    f = c.jfet(5.0, 3.8, "n", label_d="D", label_s="S")
    rail(c, f["D"][0], f["D"][0], 6.4, "$+V_{DD}$"); c.wire(f["D"], (f["D"][0], 6.4))
    _gate_in(c, f["G"], 3.0)
    c.res((3.0, f["G"][1]), (3.0, 0.5), "$R_G$", side="up"); c.ground(3.0, 0.5)
    c.res(f["S"], (f["S"][0], 0.5), "$R_S$", side="down"); c.ground(f["S"][0], 0.5)
    y = f["S"][1] - 0.2
    c.dot(f["S"][0], y); c.wire((f["S"][0], y), (6.4, y)); c.cap((6.4, y), (7.5, y), "$C_2$", side="up"); c.wire((7.5, y), (8.4, y)); c.term(8.4, y, "$V_o$", "right")
    c.save("c_source_follower")


# ======================================================================== FET small-signal models
def fet_model():
    c = Ckt(9, 4.8)
    top, bot = 3.6, 0.8
    c.term(0.4, top, "G", "left"); c.term(0.4, bot, "S", "left"); c.wire((0.4, top), (1.4, top)); c.wire((0.4, bot), (8.2, bot))
    c.plusminus(1.2, 3.0, 1.4); c.text(1.25, 2.2, "$V_{gs}$", size=10)
    c.text(2.3, 2.2, "open\n($Z_i=\\infty$)", size=8.5)
    c.wire((3.6, top), (8.2, top)); c.term(8.2, top, "D", "right"); c.term(8.2, bot, "S", "right")
    shunt(c, "I", 5.2, top, bot, "$g_mV_{gs}$"); shunt(c, "R", 7.0, top, bot, "$r_d$")
    c.save("c_fet_model")


def fet_ac(kind):
    """kind: fixed | self_unbyp | vdiv | follower | cg"""
    c = Ckt(12.5, 5.6)
    top, bot = 4.4, 0.6
    if kind == "fixed" or kind == "vdiv":
        c.wire((0.3, top), (3.6, top)); _io(c, top, bot, 0.3, 11.0)
        if kind == "fixed":
            shunt(c, "R", 1.8, top, bot, "$R_G$")
        else:
            shunt(c, "R", 1.5, top, bot, "$R_1$"); shunt(c, "R", 2.8, top, bot, "$R_2$")
        c.plusminus(3.6, 3.8, 1.2); c.text(3.65, 2.5, "$V_{gs}$", size=10)
        c.wire((5.0, top), (11.0, top))
        shunt(c, "I", 5.6, top, bot, "$g_mV_{gs}$"); shunt(c, "R", 7.6, top, bot, "$r_d$"); shunt(c, "R", 9.4, top, bot, "$R_D$")
    elif kind == "self_unbyp":
        c.wire((0.3, top), (3.4, top)); _io(c, top, bot, 0.3, 11.0)
        shunt(c, "R", 1.8, top, bot, "$R_G$")
        c.dot(3.4, top); c.text(3.4, top + 0.35, "G", size=10)
        c.dot(3.4, 2.4); c.text(3.4, 2.05, "S", size=10); c.wire((3.4, 2.4), (5.6, 2.4))
        c.plusminus(3.75, 3.95, 2.85); c.text(3.95, 3.4, "$V_{gs}$", size=9.5, ha="left")
        c.wire((5.6, top), (11.0, top))
        c.isrc((5.6, top), (5.6, 2.4), "$g_mV_{gs}$", side="up", dependent=True); c.dot(5.6, top)
        c.dot(5.6, 2.4); c.res((5.6, 2.4), (5.6, bot), "$R_S$", side="down"); c.dot(5.6, bot)
        c.res((8.2, top), (8.2, 2.4), "$r_d$", side="up"); c.wire((5.6, 2.4), (8.2, 2.4)); c.dot(8.2, top)
        shunt(c, "R", 9.9, top, bot, "$R_D$")
        c.text(2.6, 0.1, "no gate current, so $V_{gs}=V_i-I_dR_S$", size=8.5)
    elif kind == "follower":
        c.wire((0.3, top), (3.4, top)); _io(c, top, bot, 0.3, 11.0, vo=False)
        shunt(c, "R", 1.8, top, bot, "$R_G$"); c.text(3.4, 4.75, "G", size=10)
        c.wire((5.2, 2.6), (11.0, 2.6)); c.term(11.0, 2.6, "$V_o$", "right"); c.term(11.0, bot, None)
        c.isrc((5.2, bot), (5.2, 2.6), "$g_mV_{gs}$", side="up", dependent=True); c.dot(5.2, bot); c.dot(5.2, 2.6)
        shunt(c, "R", 7.2, 2.6, bot, "$r_d$"); shunt(c, "R", 9.0, 2.6, bot, "$R_S$")
        c.text(6.0, 3.6, "S (output); D at ac ground", size=9, ha="left")
        c.text(3.6, 3.2, "$V_{gs}=V_i-V_o$", size=9.5)
    elif kind == "cg":
        c.term(0.3, top, "$V_i$", "left"); c.term(0.3, bot, None); c.wire((0.3, bot), (11.0, bot))
        c.wire((0.3, top), (5.0, top)); shunt(c, "R", 2.0, top, bot, "$R_S$"); c.text(3.4, 4.75, "S", size=10)
        c.isrc((5.0, top), (7.6, top), None, dependent=True); c.text(6.3, 3.6, "$g_mV_{gs}$  ($V_{gs}=-V_i$)", size=9)
        c.res((5.0, 5.3), (7.6, 5.3), "$r_d$", side="up"); c.wire((5.0, top), (5.0, 5.3)); c.wire((7.6, top), (7.6, 5.3))
        c.wire((7.6, top), (11.0, top)); shunt(c, "R", 9.4, top, bot, "$R_D$"); c.term(11.0, top, "$V_o$", "right"); c.term(11.0, bot, None)
        c.text(3.4, 0.25, "G (ac ground)", size=9)
    c.save(f"c_fetac_{kind}")


def cmos_inverter():
    c = Ckt(8, 7.4)
    p = c.mosfet(4.0, 4.9, "p", "enh", body=False, label_d=None, label_s=None); c.line((4.45, 4.9), (4.45, 4.9 + 0.42))
    n = c.mosfet(4.0, 2.4, "n", "enh", label_d=None, label_s=None)
    # p-MOS drawn with source at top: our symbol has D top; relabel visually
    c.text(4.7, 5.95, "S", size=10, ha="left"); c.text(4.7, 3.85, "D", size=10, ha="left")
    c.text(4.7, 3.4, "D", size=10, ha="left"); c.text(4.7, 1.35, "S", size=10, ha="left")
    c.wire(p["D"], (p["D"][0], 6.6)); c.term(p["D"][0], 6.6, "$V_{SS}=+5$ V", "up")
    c.wire(p["S"], n["D"]); c.dot(4.45, 3.65); c.wire((4.45, 3.65), (6.6, 3.65)); c.term(6.6, 3.65, "$V_o$", "right")
    c.wire(n["S"], (n["S"][0], 0.8)); c.ground(n["S"][0], 0.8)
    c.wire(p["G"], (2.4, p["G"][1]), (2.4, n["G"][1]), n["G"]); c.dot(2.4, 3.2); c.wire((2.4, 3.2), (1.0, 3.2)); c.term(1.0, 3.2, "$V_i$", "left")
    c.text(5.4, 5.1, "$Q_2$ (p-MOS)", size=9.5, ha="left"); c.text(5.4, 2.4, "$Q_1$ (n-MOS)", size=9.5, ha="left")
    c.save("c_cmos_inverter")


# ======================================================================== frequency response circuits
def rc_highpass():
    c = Ckt(8, 4.4)
    top, bot = 3.4, 0.8
    c.term(0.4, top, "$V_i$", "left"); c.term(0.4, bot, None)
    c.wire((0.4, top), (1.0, top)); c.cap((1.0, top), (3.4, top), "$C$", side="up"); c.wire((3.4, top), (6.6, top))
    shunt(c, "R", 4.8, top, bot, "$R$"); c.wire((0.4, bot), (6.6, bot)); c.term(6.6, top, "$V_o$", "right"); c.term(6.6, bot, None)
    c.save("c_rc_highpass")


def bjt_lowfreq():
    c = Ckt(13, 7.4)
    t = c.bjt(6.6, 3.2, "npn")
    rail(c, 4.4, t["C"][0], 6.8)
    c.res((4.4, 6.8), (4.4, 3.2), "$R_1$", side="up"); c.res((4.4, 3.2), (4.4, 0.5), "$R_2$", side="up"); c.dot(4.4, 3.2); c.wire((4.4, 3.2), t["B"])
    c.acsrc((0.5, 0.5), (0.5, 2.0), "$V_s$", side="up"); c.res((0.5, 2.0), (0.5, 3.2), None); c.text(0.0, 2.6, "$R_s$", size=10, ha="right")
    c.wire((0.5, 3.2), (1.6, 3.2)); c.cap((1.6, 3.2), (2.8, 3.2), "$C_s$", side="up"); c.wire((2.8, 3.2), (4.4, 3.2))
    c.res((t["C"][0], 6.8), t["C"], "$R_C$", side="down"); c.dot(t["C"][0], 4.6)
    c.wire((t["C"][0], 4.6), (8.0, 4.6)); c.cap((8.0, 4.6), (9.2, 4.6), "$C_C$", side="up"); c.wire((9.2, 4.6), (10.6, 4.6))
    c.res((10.6, 4.6), (10.6, 0.5), "$R_L$", side="down"); c.term(10.6, 4.6, "$V_o$", "right")
    c.res(t["E"], (t["E"][0], 0.5), "$R_E$", side="down"); c.dot(t["E"][0], 1.9)
    c.wire((t["E"][0], 1.9), (8.4, 1.9)); c.cap((8.4, 1.9), (8.4, 0.5), "$C_E$", side="down")
    c.wire((0.5, 0.5), (10.6, 0.5)); c.ground(5.5, 0.5)
    c.save("c_bjt_lowfreq")


def miller():
    c = Ckt(13, 4.8)
    top, bot = 3.4, 0.8
    # left: original
    c.term(0.3, top, "$V_i$", "left"); c.wire((0.3, top), (1.4, top)); c.term(0.3, bot, None); c.wire((0.3, bot), (5.4, bot))
    c.wire((1.4, top), (1.4, 4.3)); c.cap((1.4, 4.3), (4.6, 4.3), "$C_f$", side="up"); c.wire((4.6, 4.3), (4.6, top))
    c.ax.add_patch(Polygon([(1.9, 3.9), (1.9, 1.6), (3.9, 2.75)], fc="white", ec=INK, lw=LW, zorder=4))
    c.text(2.55, 2.75, "$A_v$", size=10); c.wire((1.4, top), (1.4, 2.75), (1.9, 2.75)) if False else c.wire((1.4, top), (1.4, 2.75)); c.wire((1.4, 2.75), (1.9, 2.75))
    c.wire((3.9, 2.75), (4.6, 2.75), (4.6, top)); c.wire((4.6, top), (5.4, top)); c.term(5.4, top, "$V_o$", "right"); c.term(5.4, bot, None)
    c.text(6.4, 2.6, "⇒", size=20)
    # right: Miller equivalent
    x = 7.2
    c.term(x, top, "$V_i$", "left"); c.wire((x, top), (x + 1.4, top)); c.term(x, bot, None); c.wire((x, bot), (x + 5.4, bot))
    c.cap((x + 1.4, top), (x + 1.4, bot), "$C_{Mi}$", side="up"); c.dot(x + 1.4, top); c.dot(x + 1.4, bot)
    c.ax.add_patch(Polygon([(x + 2.0, 3.9), (x + 2.0, 1.6), (x + 3.9, 2.75)], fc="white", ec=INK, lw=LW, zorder=4)); c.text(x + 2.6, 2.75, "$A_v$", size=10)
    c.wire((x + 1.4, top), (x + 1.75, top), (x + 1.75, 2.75), (x + 2.0, 2.75))
    c.wire((x + 3.9, 2.75), (x + 4.4, 2.75), (x + 4.4, top), (x + 5.4, top))
    c.cap((x + 4.4, top), (x + 4.4, bot), "$C_{Mo}$", side="down"); c.dot(x + 4.4, bot)
    c.term(x + 5.4, top, "$V_o$", "right"); c.term(x + 5.4, bot, None)
    c.save("c_miller")


# ======================================================================== labs
def lab_cb():
    c = Ckt(13, 6.2)
    t = c.bjt(6.2, 3.2, "npn"); top, bot = 5.4, 0.8
    c.text(7.2, 3.0, "BC547", size=9, ha="left")
    c.wire(t["B"], (5.3, top)); c.wire((0.6, top), (12.4, top)); c.dot(5.3, top); c.text(5.0, 4.4, "B (common)", size=8.5, ha="right")
    # input (emitter) loop
    c.wire(t["E"], (t["E"][0], bot), (5.9, bot)); c.meter((5.9, bot), (4.7, bot), "A", "$I_E$ (0–30 mA)", side="down")
    c.wire((4.7, bot), (4.3, bot)); c.dot(4.3, bot); c.meter((4.3, bot), (4.3, top), "V", None); c.dot(4.3, top)
    c.text(3.85, 3.1, "$V_{EB}$", size=9.5, ha="right")
    c.res((4.3, bot), (2.0, bot), "$R_E$ = 1 kΩ", side="down"); c.wire((2.0, bot), (0.6, bot))
    c.battery((0.6, bot), (0.6, top), None, plus_at_end=True); c.text(1.0, 2.4, "$V_{EE}$\n(0–30 V)", size=9, ha="left")
    # output (collector) loop
    c.wire(t["C"], (7.4, t["C"][1])); c.dot(7.4, t["C"][1]); c.meter((7.4, t["C"][1]), (7.4, top), "V", None); c.dot(7.4, top)
    c.text(7.85, 4.8, "$V_{CB}$", size=9.5, ha="left")
    c.wire((7.4, t["C"][1]), (8.3, t["C"][1])); c.meter((8.3, t["C"][1]), (9.6, t["C"][1]), "A", "$I_C$", side="down")
    c.res((9.6, t["C"][1]), (11.6, t["C"][1]), "$R_C$ = 1 kΩ", side="down"); c.wire((11.6, t["C"][1]), (12.4, t["C"][1]))
    c.battery((12.4, top), (12.4, t["C"][1]), None, plus_at_end=True); c.text(12.8, 4.8, "$V_{CC}$\n(0–30 V)", size=9, ha="left")
    c.save("c_lab_cb")


def lab_rectifier(full=False, filt=False):
    c = Ckt(11, 6.0)
    tr = c.transformer(1.6, 1.0, 4.6, ct=full)
    c.wire((0.4, 4.6), tr["P1"]); c.wire((0.4, 1.0), tr["P2"]); c.text(0.15, 2.8, "230 V\n50 Hz", size=9, ha="right")
    c.term(0.4, 4.6, None); c.term(0.4, 1.0, None)
    xr = 7.2
    if not full:
        c.wire(tr["S1"], (2.6, 4.6)); c.diode((2.6, 4.6), (5.0, 4.6), "1N4007", side="up"); c.wire((5.0, 4.6), (xr, 4.6))
        c.wire(tr["S2"], (xr, 1.0))
    else:
        c.wire(tr["S1"], (2.6, 4.6)); c.diode((2.6, 4.6), (5.0, 4.6), "$D_1$", side="up"); c.wire((5.0, 4.6), (xr, 4.6))
        c.wire(tr["S2"], (2.6, 1.0)); c.diode((2.6, 1.0), (5.0, 1.0), "$D_2$", side="down"); c.wire((5.0, 1.0), (5.6, 1.0), (5.6, 4.6))
        c.dot(5.6, 4.6)
        c.wire(tr["CT"], (3.2, 2.8), (3.2, 0.3), (xr, 0.3)); c.text(3.0, 3.1, "CT", size=9)
        c.wire((xr, 0.3), (xr, 1.0)) if False else None
    ybot = 0.3 if full else 1.0
    c.pot((xr, 4.6), (xr, ybot), "$R_L$", side="down") if not filt else c.pot((xr, 4.6), (xr, ybot), "$R_L$", side="down")
    c.wire((xr, 4.6), (10.0, 4.6)); c.wire((xr, ybot), (10.0, ybot))
    c.meter((10.0, 4.6), (10.0, ybot), "V", None); c.text(10.5, (4.6 + ybot) / 2, "$V_{dc}$\n(0–20 V)", size=9, ha="left")
    if filt:
        c.cap((8.6, 4.6), (8.6, ybot), "$C$", side="down", polar=True); c.dot(8.6, 4.6); c.dot(8.6, ybot)
    c.dot(xr, 4.6); c.dot(xr, ybot)
    nm = "c_lab_" + ("fwr" if full else "hwr") + ("_c" if filt else "")
    c.save(nm)


def mos_symbols():
    """Symbol sheet: n/p JFET, n/p D-MOSFET, n/p E-MOSFET."""
    c = Ckt(15.6, 4.2)
    items = [("jfet", "n", None, "n-JFET"), ("jfet", "p", None, "p-JFET"),
             ("mos", "n", "dep", "n D-MOSFET"), ("mos", "p", "dep", "p D-MOSFET"),
             ("mos", "n", "enh", "n E-MOSFET"), ("mos", "p", "enh", "p E-MOSFET")]
    for i, (dev, kind, mode, nm) in enumerate(items):
        cx = 1.5 + i * 2.55
        if dev == "jfet":
            c.jfet(cx, 2.4, kind, label_g="G", label_d="D", label_s="S")
        else:
            c.mosfet(cx, 2.4, kind, mode=mode, label_g="G", label_d="D", label_s="S")
        c.text(cx, 0.35, nm, size=9.5, weight="bold")
    c.save("c_mos_symbols")


def run_all():
    h_fixed(); h_unbypassed(); h_unbypassed(True); h_follower(); h_follower_out(); h_collfb()
    giacoletto(); pi_models(); t_model(); sedra_75()
    comp_diode_emitter(); comp_ico_diode(); comp_thermistor(); comp_thermistor(True); zener_base_problem(); collfb_problem()
    darlington_pair(); darlington_selfbias(); darlington_selfbias(True); current_mirror()
    jfet_fixed(); jfet_self(); jfet_self(True, "c_jfet_self_cs"); fet_divider(); fet_divider("c_dmos_vdiv", "dep", False)
    fet_divider("c_emos_vdiv", "enh", False); jfet_self(False, "c_dmos_self", "dep"); emos_feedback(); dmos_zero_bias(); jfet_cg(); source_follower()
    fet_model(); mos_symbols()
    for k in ("fixed", "self_unbyp", "vdiv", "follower", "cg"):
        fet_ac(k)
    cmos_inverter(); rc_highpass(); bjt_lowfreq(); miller()
    lab_cb()
    for full in (False, True):
        for filt in (False, True):
            lab_rectifier(full, filt)


if __name__ == "__main__":
    run_all(); print("ok")
