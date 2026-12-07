# Chapter 24: MOSFETs: depletion, enhancement, CMOS and biasing

*Class notes EDC End Notes, p. 16 ("structure, E-MOSFET, D-MOSFET, CS/CG/CD, CMOS: in ppt") · slides: MOSFET (all slides), FET Construction and Analysis (pp. 29–45, 62–68), FET DC Biasing (pp. 27–42)*

::: words
| Word / symbol | Plain meaning |
|---|---|
| MOSFET | **metal-oxide-semiconductor FET**; the gate is a metal plate separated from the channel by a thin **SiO₂** insulator |
| IGFET | **insulated-gate FET**, another name for the MOSFET |
| Substrate (SS, body) | the lightly doped p-type base wafer on which an n-channel MOSFET is built |
| D-MOSFET | **depletion-type**: a channel is **built in** during manufacture; conducts at $V_{GS}=0$ |
| E-MOSFET | **enhancement-type**: **no** channel at $V_{GS}=0$; the gate must induce one |
| Depletion mode | $V_{GS}<0$ (n-channel): carriers pushed out, $I_D<I_{DSS}$ |
| Enhancement mode | $V_{GS}>0$ (n-channel): extra carriers pulled in, $I_D>I_{DSS}$ |
| $V_T$ ($V_{GS(Th)}$) | **threshold voltage**: the gate voltage at which the E-MOSFET's channel forms |
| $k$ | E-MOSFET constant in $I_D=k(V_{GS}-V_T)^2$, unit A/V² |
| $I_{D(on)}$, $V_{GS(on)}$ | one data-sheet point used to find $k$ |
| $V_{DS(sat)}$ | drain voltage at which the E-MOSFET current saturates: $V_{GS}-V_T$ |
| CMOS | **complementary MOS**: an n-channel and a p-channel MOSFET on the same chip |
| CS / CG / CD | common-source / common-gate / common-drain (source follower) |
| ESD | electrostatic discharge, which can puncture the thin oxide |
:::

::: kid A tap with an insulated handle
In a JFET the "hand" squeezing the hose is a pn junction. In a MOSFET the gate is a metal plate that does not touch the channel at all: it is separated by glass (SiO₂). It works by **electric attraction** only, like a magnet pulling filings through paper. Because the glass blocks all current, the input resistance is enormous. A **depletion** MOSFET comes with a hose already in place, so the gate can squeeze it *or* widen it. An **enhancement** MOSFET has no hose until the gate pulls enough electrons up to the surface to make one, at the **threshold** voltage $V_T$.
:::

## 24.1 Depletion-type MOSFET

### Construction (MOSFET slides)

A lightly doped **p-type substrate** carries two heavily doped **n⁺ regions** (source and drain) joined by a thin, diffused **n-channel**. A thin layer of **SiO₂** covers the channel, and the metal **gate** sits on top. There is **no electrical connection** between the gate and the channel. The substrate may have its own terminal SS (often connected to the source internally).

### Operation: two modes

* **$V_{GS}=0$:** the built-in channel conducts; $I_D=I_{DSS}$ (like a JFET).
* **Depletion mode, $V_{GS}<0$:** the negative gate repels electrons from the channel towards the substrate and attracts holes from the substrate; recombination reduces the free electrons, so $I_D<I_{DSS}$, down to zero at $V_{GS}=V_P$.
* **Enhancement mode, $V_{GS}>0$:** the positive gate draws extra electrons into the channel, so $I_D>I_{DSS}$ and rises rapidly.

The same **Shockley equation** applies on both sides of zero (the D-MOSFET is also called a **depletion–enhancement** MOSFET):

$$I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2\qquad(V_{GS}\text{ may be positive}).$$

{{fig p_mos_char|Transfer curves. Left: D-MOSFET, the Shockley curve continues to the right of $V_{GS}=0$ (enhancement mode). Right: E-MOSFET, no current until $V_{GS}=V_T$, then $I_D=k(V_{GS}-V_T)^2$.|100}}

**p-channel D-MOSFET:** n-substrate, p-channel; all polarities and current directions reversed.

::: watch
@yt 9LE-Bl5XBYo | Depletion type Mosfet (D-MOSFET) // in hindi | True Point | Hindi | length not checked | video 34 of 43, for §24.1 Depletion-type MOSFET
:::

## 24.2 Enhancement-type MOSFET

### Construction

Same as the D-MOSFET **but with no channel** between the n⁺ source and drain regions: the SiO₂ sits directly on the p-substrate.

### Operation

1. **$V_{GS}=0$:** no channel, so $I_D\approx0$ even with $V_{DS}$ applied (very different from the JFET and D-MOSFET, where $I_D=I_{DSS}$).
2. **$V_{GS}>0$:** the positive gate pushes holes deeper into the substrate and attracts the substrate's **minority electrons** to the surface under the oxide. The SiO₂ stops them reaching the gate, so they accumulate.
3. **$V_{GS}=V_T$:** enough electrons have gathered to form an **induced n-channel** (an *inversion layer*) linking source and drain. Measurable current starts. $V_T$ is the **threshold voltage**.
4. **$V_{GS}>V_T$:** more electrons, a thicker channel, more $I_D$.
5. **$V_{GS}$ fixed, $V_{DS}$ increasing:** $V_{DG}$ grows, so the gate attracts fewer electrons near the drain; the channel narrows at the drain end and **pinches off** at $V_{DS(sat)}=V_{GS}-V_T$. Beyond that $I_D$ saturates. (Slide example: with $V_{GS}=8$ V, raising $V_{DS}$ from 2 to 5 V changes $V_{GD}$ from +6 to +3 V.)

### The E-MOSFET law

$$\boxed{I_D=k(V_{GS}-V_T)^2}\qquad(V_{GS}\ge V_T),\qquad k=\frac{I_{D(on)}}{(V_{GS(on)}-V_T)^2},\qquad V_{DS(sat)}=V_{GS}-V_T.$$

The E-MOSFET works **only in the enhancement mode**: $V_{GS}$ is always positive for n-channel.

{{fig p_mos_drain|Drain characteristics. Left: D-MOSFET with curves for positive and negative $V_{GS}$. Right: E-MOSFET; the dashed locus is $V_{DS(sat)}=V_{GS}-V_T$.|100}}

::: ex Example 24.1: Finding $k$ and plotting the E-MOSFET curve
**Given:** $V_T=2$ V, and the data sheet gives $I_{D(on)}=10$ mA at $V_{GS(on)}=8$ V. **Find:** $k$, $I_D$ at $V_{GS}=4,6$ V, and $V_{DS(sat)}$ at $V_{GS}=6$ V.

**Step 1:** $k=\dfrac{10}{(8-2)^2}=0.278$ mA/V².
**Step 2:** $V_{GS}=4$: $I_D=0.278(2)^2=1.11$ mA. $V_{GS}=6$: $0.278(4)^2=4.44$ mA.
**Step 3:** $V_{DS(sat)}=6-2=4$ V.

**Answer:** $k=0.278\times10^{-3}$ A/V²; 1.11 mA; 4.44 mA; 4 V.
:::

### Symbols

{{fig c_mos_symbols|FET symbols, n- and p-channel. JFET: arrow on the gate. D-MOSFET: **solid** channel line (channel exists). E-MOSFET: **broken** channel line (no channel until induced). The arrow points **in** for n-channel and **out** for p-channel; the gate line of a MOSFET does not touch the channel (insulated).|98}}

### JFET vs D-MOSFET vs E-MOSFET

| | JFET | D-MOSFET | E-MOSFET |
|---|---|---|---|
| Gate | pn junction | insulated (SiO₂) | insulated (SiO₂) |
| Channel at $V_{GS}=0$ | yes | yes (built in) | **no** |
| $V_{GS}$ range (n-ch.) | $V_P$ to 0 | $V_P$ to positive | above $V_T$ only |
| Law | Shockley | Shockley | $k(V_{GS}-V_T)^2$ |
| Input resistance | ~10⁹ Ω | ~10¹⁰–10¹⁵ Ω | ~10¹⁰–10¹⁵ Ω |
| Biasing | fixed, self, divider | self, divider, zero bias | feedback, divider |

::: watch
@yt YoFiusyZ1Ug | Enhancement type MOSFET (E-MOSFET) // in hindi | True Point | Hindi | length not checked | video 35 of 43, for §24.2 Enhancement-type MOSFET
:::

## 24.3 Handling MOSFETs (slides)

The SiO₂ layer is only nanometres thick. A static charge on a finger (thousands of volts) can puncture it and destroy the device. Precautions:

* Always transport MOSFETs in **static-sensitive (antistatic) bags** or conductive foam.
* Always wear a **grounded wrist strap** when handling them.
* Do not insert or remove them with the power on.
* In circuits, add **voltage-limiting devices** between gate and source, such as **back-to-back Zener diodes**, to clip any transient.

## 24.4 CMOS (slides; class p. 16)

**CMOS** (complementary MOSFET) places a p-channel and an n-channel E-MOSFET on the same substrate.

**Advantages:** useful in logic design; very high input impedance; faster switching; **very low power** (one of the two transistors is always off, so no dc current flows in either logic state).

### The CMOS inverter

{{fig c_cmos_inverter|CMOS inverter: both gates tied to $V_i$, both drains to $V_o$. The p-MOS ($Q_2$) source goes to $V_{SS}=+5$ V, the n-MOS ($Q_1$) source to ground.|56}}

* **$V_i=5$ V (logic 1):** $V_{GS1}=5$ V > $V_T$, so $Q_1$ is **on** (low resistance). For $Q_2$, $V_{GS2}=V_i-V_{SS}=0$ V, below its threshold, so $Q_2$ is **off** (very high resistance). The voltage divider gives $V_o\approx0$ V (logic 0).
* **$V_i=0$ V (logic 0):** $V_{GS1}=0$, $Q_1$ **off**; $V_{GS2}=0-5=-5$ V, so the p-MOS $Q_2$ is **on**. $V_o\approx V_{SS}=5$ V (logic 1).

| $V_i$ | $Q_1$ (n) | $Q_2$ (p) | $V_o$ |
|---|---|---|---|
| 0 V (0) | OFF | ON | 5 V (1) |
| 5 V (1) | ON | OFF | ≈0 V (0) |

{{fig p_cmos_vtc|CMOS inverter transfer curve: the output snaps from 5 V to 0 V around $V_i\approx V_{SS}/2$.|60}}

::: watch
@yt 3B_YcPG3GKI | CMOS inverter transfer characteristics (Hindi) | LEARN AND GROW | Hindi | length not checked | video 36 of 43, for §24.4 CMOS (slides; class p. 16)
:::

## 24.5 FET configurations (class p. 16)

As with the BJT (CE/CB/CC), a FET can be used in three configurations, named after the terminal common to input and output:

| | Common source (CS) | Common gate (CG) | Common drain (CD, source follower) |
|---|---|---|---|
| Input / output | gate / drain | source / drain | gate / source |
| Voltage gain | high, inverting ($-g_mR_D$) | high, non-inverting | ≈1, non-inverting |
| Input impedance | very high | low ($\approx1/g_m$) | very high |
| Output impedance | medium ($R_D$) | medium ($R_D$) | low ($\approx1/g_m$) |
| BJT analogue | CE | CB | CC (emitter follower) |

The ac analysis of each is in Chapter 25.

## 24.6 Biasing the D-MOSFET (slides pp. 27–33)

The D-MOSFET obeys Shockley's equation, so **every JFET method works**, with one difference: **$V_{GS}$ may be positive**, so the transfer curve must be extended to the right of the $I_D$ axis (plot e.g. $V_{GS}=+1$ V too).

{{fig c_dmos_self|D-MOSFET self-bias (slide 28): 20 V, $R_D=6.2$ kΩ, $R_S=2.4$ kΩ, $R_G=1$ MΩ, $I_{DSS}=8$ mA, $V_P=-8$ V.|54}}

::: ex Example 24.2: D-MOSFET self-bias (slides pp. 28–29)
**Given:** as in the figure. **Find:** the Q-point.

**Step 1:** $V_{GS}=-2.4I_D$; $I_D=8\left(1-\dfrac{2.4I_D}{8}\right)^2=8(1-0.3I_D)^2$ → $0.72I_D^2-5.8I_D+8=0$.
**Step 2:** $I_D=\dfrac{5.8\pm\sqrt{33.64-23.04}}{1.44}=1.77$ mA (or 6.29 mA, giving $V_{GS}=-15$ V: reject).
**Step 3:** $V_{GS}=-2.4\times1.77=-4.24$ V; $V_{DS}=20-1.77(6.2+2.4)=4.8$ V.

**Answer:** $I_D=1.77$ mA, $V_{GS}=-4.24$ V, $V_{DS}\approx4.8$ V. (The slide's graphical reading is 1.7 mA and −4.3 V, which gives $V_{DS}=5.4$ V.)
:::

{{fig c_dmos_vdiv|n-channel D-MOSFET with divider bias (slide 30): 18 V, $R_1=110$ MΩ, $R_2=10$ MΩ, $R_D=1.8$ kΩ, $R_S=750\ \Omega$, $I_{DSS}=6$ mA, $V_P=-3$ V.|56}}

::: ex Example 24.3: D-MOSFET divider bias (slides pp. 30–32)
**Find:** (a) the Q-point; (b) the Q-point if $R_S$ is reduced to 150 Ω.

**Step 1:** $V_G=18\times\dfrac{10}{120}=1.5$ V.
**Step 2:** $V_{GS}=1.5-0.75I_D$; bias line: $I_D=0\Rightarrow V_{GS}=1.5$ V; $V_{GS}=0\Rightarrow I_D=2$ mA.
**Step 3:** $I_D=6\left(1+\dfrac{1.5-0.75I_D}{3}\right)^2=6(1.5-0.25I_D)^2$ → $I_D=3.12$ mA.
**Step 4:** $V_{GS}=1.5-0.75\times3.12=-0.84$ V; $V_{DS}=18-3.12(1.8+0.75)=10.05$ V.
**(b) Step 5:** $V_{GS}=1.5-0.15I_D$; solving gives $I_D=7.56$ mA, $V_{GS}=+0.37$ V: the D-MOSFET is now in **enhancement mode**. $V_{DS}=18-7.56\times1.95=3.27$ V.

**Answer:** (a) 3.1 mA, −0.8 V, $V_{DS}=10.1$ V (slide: 3.1 mA, −0.8 V). (b) 7.6 mA, +0.35 V (slide reading).

{{fig p_mos_bias_q|Graphical Q-points. Left: D-MOSFET divider bias (Example 24.3a). Right: E-MOSFET feedback bias (Example 24.5).|100}}
:::

::: ex Example 24.4: D-MOSFET zero bias (slide p. 33)
**Given:** $V_{DD}=20$ V, $R_D=1.5$ kΩ, gate tied to source ($V_{GS}=0$), $I_{DSS}=10$ mA, $V_P=-4$ V.

{{fig c_dmos_zero|D-MOSFET "fixed" (zero) bias: the gate is tied to the source, so $V_{GS}=0$.|46}}

**Step 1:** $V_{GS}=0\Rightarrow I_D=I_{DSS}=10$ mA.
**Step 2:** $V_{DS}=20-10\times1.5=5$ V.

**Answer:** $I_D=10$ mA, $V_{DS}=5$ V. Only a D-MOSFET (or JFET) can be biased this way: an E-MOSFET would be off.
:::

## 24.7 Biasing the E-MOSFET (slides pp. 34–42)

### Feedback bias

{{fig c_emos_feedback|E-MOSFET drain-feedback bias: $R_G$ from drain to gate. No gate current, so $V_G=V_D$ and $V_{GS}=V_{DS}$.|54}}

Since $I_G=0$, no voltage drops across $R_G$ and $V_{GS}=V_{DS}$:

$$\boxed{V_{GS}=V_{DD}-I_DR_D}\qquad\text{bias line from }(0,\ V_{DD}/R_D)\text{ to }(V_{DD},\ 0).$$

::: ex Example 24.5: E-MOSFET feedback bias (Boylestad Ex. 7.11; slides pp. 36–38)
**Given:** $V_{DD}=12$ V, $R_D=2$ kΩ, $R_G=10$ MΩ, $V_T=3$ V, $I_{D(on)}=6$ mA at $V_{GS(on)}=8$ V. **Find:** the Q-point.

**Step 1:** $k=\dfrac{6}{(8-3)^2}=0.24$ mA/V².
**Step 2:** $I_D=0.24(12-2I_D-3)^2=0.24(9-2I_D)^2$ → $0.96I_D^2-9.64I_D+19.44=0$.
**Step 3:** $I_D=\dfrac{9.64\pm\sqrt{92.93-74.65}}{1.92}=2.79$ mA (or 7.25 mA, giving $V_{GS}=-2.5$ V < $V_T$: reject).
**Step 4:** $V_{GS}=V_{DS}=12-2\times2.79=6.41$ V.

**Answer:** $I_D=2.79$ mA, $V_{GS}=V_{DS}=6.4$ V (graphical: 2.75 mA, 6.4 V).
:::

::: ex Example 24.6: E-MOSFET feedback with a source resistor (slides pp. 39–40, IRF150)
**Given:** $V_{DD}=22$ V, $R_D=1.2$ kΩ, $R_S=510\ \Omega$, $R_G=1$ MΩ (drain to gate), $V_{GS(Th)}=4$ V, $I_{D(on)}=5$ mA at $V_{GS(on)}=7.5$ V. **Find:** the Q-point.

**Step 1:** $k=\dfrac{5}{(7.5-4)^2}=0.408$ mA/V².
**Step 2:** $V_G=V_D$, so $V_{GS}=V_D-V_S=V_{DD}-I_D(R_D+R_S)=22-1.71I_D$.
**Step 3:** $I_D=0.408(18-1.71I_D)^2$ → $I_D=7.95$ mA.
**Step 4:** $V_{GS}=22-1.71\times7.95=8.41$ V ($=V_{DS}$).

**Answer:** $I_D\approx7.9$ mA, $V_{GS}=V_{DS}\approx8.4$ V (the hand-drawn graph on slide p. 40 crosses at about the same point).
:::

### Voltage-divider bias

{{fig c_emos_vdiv|E-MOSFET divider bias: $V_G=V_{DD}R_2/(R_1+R_2)$ and $V_{GS}=V_G-I_DR_S$.|56}}

$$V_G=\frac{R_2V_{DD}}{R_1+R_2},\qquad V_{GS}=V_G-I_DR_S,\qquad V_{DS}=V_{DD}-I_D(R_S+R_D).$$

::: ex Example 24.7: E-MOSFET divider bias (Boylestad Ex. 7.13; slide p. 42)
**Given:** $V_{DD}=40$ V, $R_1=22$ MΩ, $R_2=18$ MΩ, $R_D=3$ kΩ, $R_S=0.82$ kΩ, $V_T=5$ V, $I_{D(on)}=3$ mA at $V_{GS(on)}=10$ V. **Find:** the Q-point.

**Step 1:** $V_G=40\times\dfrac{18}{40}=18$ V; bias line from $V_{GS}=18$ V to $I_D=18/0.82=21.95$ mA.
**Step 2:** $k=\dfrac{3}{(10-5)^2}=0.12$ mA/V².
**Step 3:** $I_D=0.12(18-0.82I_D-5)^2=0.12(13-0.82I_D)^2$ → $I_D=6.72$ mA.
**Step 4:** $V_{GS}=18-0.82\times6.72=12.5$ V; $V_{DS}=40-6.72(3+0.82)=14.3$ V.

**Answer:** $I_D\approx6.7$ mA, $V_{GS}=12.5$ V, $V_{DS}\approx14.3$ V (slide: 6.7 mA, 12.5 V).
:::

::: flag Slides p. 38 title
The slide titled "Q-point for the E-MOSFET **Fixed** Bias" shows the **feedback**-bias Q-point (bias line from $V_{DD}/R_D$ to $V_{DD}$). There is no fixed-bias E-MOSFET example in the deck.
:::

::: trap Which equation for which device?
JFET and D-MOSFET → Shockley, $I_{DSS}$ and $V_P$. E-MOSFET → $k(V_{GS}-V_T)^2$. For the E-MOSFET reject any root with $V_{GS}<V_T$; for the D-MOSFET a positive $V_{GS}$ is allowed.
:::

::: watch
@yt Ae8L9-WOiVE | MOSFET Biasing : Enhancement Type MOSFET Biasing Explained | ALL ABOUT ELECTRONICS | English | length not checked | video 37 of 43, for §24.7 Biasing the E-MOSFET (slides pp. 34–42)
:::

## 24.8 Practice

::: try Questions for Chapter 24
1. Explain the construction and operation of an n-channel D-MOSFET in (a) depletion mode, (b) enhancement mode.
2. Explain how the channel is induced in an E-MOSFET. Define $V_T$.
3. Compare JFET, D-MOSFET and E-MOSFET (gate, channel, law, input resistance).
4. An E-MOSFET has $V_T=3$ V and $I_D=8$ mA at $V_{GS}=7$ V. Find $k$, $I_D$ at $V_{GS}=5$ V and $V_{DS(sat)}$ at $V_{GS}=5$ V.
5. A D-MOSFET has $I_{DSS}=6$ mA, $V_P=-3$ V. Find $I_D$ at $V_{GS}=-1$ V and $V_{GS}=+1$ V.
6. Why must MOSFETs be handled carefully? List three precautions.
7. Explain the CMOS inverter with a truth table. Why does it consume almost no power?
8. E-MOSFET feedback bias: $V_{DD}=15$ V, $R_D=3$ kΩ, $V_T=2$ V, $k=0.5$ mA/V². Find $I_D$ and $V_{DS}$.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

See §24.1.
</details>

<details markdown="1"><summary>Solution 2</summary>

See §24.2, steps 1–4. $V_T$ is the $V_{GS}$ at which enough minority electrons collect under the oxide to form a conducting n-channel.
</details>

<details markdown="1"><summary>Solution 3</summary>

See the comparison table in §24.2.
</details>

<details markdown="1"><summary>Solution 4</summary>

**Step 1:** $k=\dfrac{8}{(7-3)^2}=0.5$ mA/V². **Step 2:** $I_D=0.5(5-3)^2=2$ mA. **Step 3:** $V_{DS(sat)}=5-3=2$ V.

**Answer:** 0.5 mA/V², 2 mA, 2 V.
</details>

<details markdown="1"><summary>Solution 5</summary>

$V_{GS}=-1$: $6(1-1/3)^2=6(0.667)^2=2.67$ mA. $V_{GS}=+1$: $6(1+1/3)^2=6(1.333)^2=10.67$ mA (enhancement mode, above $I_{DSS}$).
</details>

<details markdown="1"><summary>Solution 6</summary>

See §24.3.
</details>

<details markdown="1"><summary>Solution 7</summary>

See §24.4. In either state one transistor is off, so there is no dc path from $V_{SS}$ to ground; current flows only briefly while switching.
</details>

<details markdown="1"><summary>Solution 8</summary>

**Step 1:** $V_{GS}=15-3I_D$; $I_D=0.5(13-3I_D)^2$ → $4.5I_D^2-40I_D+84.5=0$.
**Step 2:** $I_D=\dfrac{40\pm\sqrt{1600-1521}}{9}=\dfrac{40\pm8.89}{9}=3.46$ mA (or 5.43 mA, giving $V_{GS}=-1.3$ V: reject).
**Step 3:** $V_{DS}=V_{GS}=15-3\times3.457=4.63$ V.

**Answer:** $I_D=3.46$ mA, $V_{DS}=4.63$ V.
</details>
:::
