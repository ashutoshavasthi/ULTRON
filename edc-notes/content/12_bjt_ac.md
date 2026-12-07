# Chapter 18: AC analysis of the BJT

*Class notes pp. 46–54 · slides: AC Analysis re model of BJT · scans: "CE emitter-bias", "Emitter follower", "Collector DC feedback"*

::: words
| Word / symbol | Plain meaning |
|---|---|
| AC analysis | studying how the amplifier treats the small **signal** (as opposed to the dc bias) |
| Small-signal | so small that the transistor behaves like a straight-line (linear) device around its Q-point |
| Model | a simple equivalent circuit that behaves like the transistor for ac |
| $r_e$ model | model using $r_e$ (a small resistor) and a current source |
| Hybrid ($h$) model | model using the $h$-parameters $h_{ie},h_{re},h_{fe},h_{oe}$ |
| $r_e$ | **ac emitter resistance** $=26\text{ mV}/I_E$ ($I_E$ is the **dc** emitter current at Q) |
| $\beta r_e$ | what the base "sees" looking into the transistor |
| $r_o$ | transistor **output resistance** (large, tens of kΩ) $\approx V_A/I_{CQ}$ |
| $V_A$ | **Early voltage** (about 50–200 V) |
| $Z_i$ | **input impedance**: resistance the signal source sees |
| $Z_o$ | **output impedance**: resistance seen looking back from the load |
| $Z_b$ | impedance looking into the **base** of the transistor (excluding $R_B$) |
| $A_v=V_o/V_i$ | **voltage gain** |
| $A_i=I_o/I_i$ | **current gain** |
| $V_i$, $V_o$, $I_i$, $I_o$ | input and output **ac** voltages and currents |
| Bypass capacitor $C_E$ | capacitor across $R_E$: shorts it for ac, leaves it for dc |
| Coupling capacitor $C_1$, $C_2$ | pass the ac signal but block dc between stages |
| Short circuit / open circuit | a wire (0 Ω) / a break (∞ Ω) |
| Dependent (controlled) source | a current source whose value depends on another current, e.g. $\beta I_b$ |
| $h_{ie}$, $h_{re}$, $h_{fe}$, $h_{oe}$ | input impedance, reverse-voltage ratio, forward-current ratio, output admittance |
| $\parallel$ | in parallel with |
:::

::: kid Two jobs: "set the tap" and "wiggle the tap"
In Chapter 17 you **set** the transistor to its resting point using dc. Now a tiny signal (a voice, a radio wave) is added on top and makes the operating point **wiggle a little** around Q. For the wiggles we do not need the whole complicated transistor. We replace it by a **simple cartoon** made of a resistor and a current source: the **small-signal model**. Then the amplifier is just resistors and one "controlled current source", and we can calculate **how big the input and output resistances are** ($Z_i$, $Z_o$) and **how much it amplifies** ($A_v$, $A_i$).
:::

## 18.1 Small-signal ac analysis

A **model** is an equivalent circuit that represents the ac behaviour of the transistor, built from circuit elements that approximate its behaviour under specific operating conditions. Two models are common in small-signal ac analysis (class notes p. 46):

1. the **$r_e$ model**;
2. the **hybrid equivalent model**.

### How to get the ac equivalent circuit (four steps)

1. Set all **dc sources to zero** and replace them by a **short circuit**. (The supply $V_{CC}$ becomes an ac ground because a battery does not change during the signal.)
2. Replace all **capacitors** by **short circuits** (coupling and bypass capacitors are large enough to be wires at signal frequencies).
3. **Remove all elements bypassed** by the short circuits from steps 1 and 2.
4. **Redraw** the network in a more convenient form.

### The four amplifier quantities

$$Z_i=\frac{V_i}{I_i},\qquad Z_o=\frac{V_o}{I_o}\Big|_{\text{source}=0},\qquad A_v=\frac{V_o}{V_i},\qquad A_i=\frac{I_o}{I_i}.$$

## 18.2 The $r_e$ model

BJTs are basically **current-controlled devices**, so the $r_e$ model uses **a diode and a current source** to copy the transistor. *Disadvantage:* it is **sensitive to the dc level** ($r_e$ depends on the operating current), so it is valid only for the specific bias condition.

### CE model

{{fig c_re_model_diode|CE $r_e$ model: the base–emitter diode has ac resistance $r_e$; the collector supplies a current $\beta I_b$.|68}}

**Deriving the input impedance.**
**Step 1.** The base–emitter voltage is across the diode's ac resistance $r_e$, carrying the **emitter** current: $V_{be}=I_er_e$.
**Step 2.** $I_e=I_c+I_b=\beta I_b+I_b=(\beta+1)I_b$.
**Step 3.** So $V_{be}=(\beta+1)I_br_e$ and $Z_i=\dfrac{V_{be}}{I_b}=(\beta+1)r_e$.
**Step 4.** Since $\beta\gg1$:
$$\boxed{Z_i=\beta r_e}\ (\text{more exactly }(\beta+1)r_e).$$
The diode is replaced by its ac resistance and, seen from the base, looks like $\beta r_e$:

{{fig c_re_model_ce|CE model with $\beta r_e$ at the input, the controlled source $\beta I_b$ and the output resistance $r_o$.|68}}

**The value of $r_e$:**
$$\boxed{r_e=\frac{26\ \text{mV}}{I_E}}\qquad(I_E\text{ is the dc emitter current at the Q-point}).$$
This is the diode ac resistance $\eta V_T/I$ from Chapter 2 with $\eta=1$ and $V_T\approx26$ mV.

::: ex Example 18.0: Computing $r_e$
**Given:** $I_E=2.4$ mA.
**Step 1.** $r_e=\dfrac{26\ \text{mV}}{2.4\ \text{mA}}$.
**Step 2.** Both in the same prefix (milli): $\dfrac{26}{2.4}=10.8\ \Omega$.
**Answer:** $r_e=10.8\ \Omega$. (Bigger bias current ⇒ smaller $r_e$.)
:::

**Early voltage and $r_o$.** In the output characteristic the constant-$I_B$ lines slope slightly upward. Extended backwards they all meet the $V_{CE}$-axis at $-V_A$ (**Early voltage**).

{{fig p_early|Early effect: the extended lines meet at $-V_A$; the slope of each line is $1/r_o$.|66}}

$$r_o=\frac{\Delta V}{\Delta I}=\frac{V_A+V_{CEQ}}{I_{CQ}}\ \approx\ \boxed{\frac{V_A}{I_{CQ}}}.$$
A large $r_o$ (tens of kΩ) sits in parallel with the current source and is often ignored when $r_o\ge10R_C$.

### CB model

{{fig c_re_model_cb|CB $r_e$ model: input $r_e$, source $\alpha I_e\approx I_e$, output $r_o$.|68}}

In the common-base configuration the input looks into the emitter: $\boxed{Z_i=r_e}$ (very small). The output source is $\alpha I_e$ ($\alpha\approx1$).

### CC model
For the common-collector configuration the **CE model is used** (no separate model), as your slide says.

### NPN versus PNP
The **dc** analysis differs (currents and voltages reversed) but the **ac** equivalent circuit is **the same**, because the signal swings both positive and negative.

### Key results (class note p. 47)

| Configuration | Input impedance seen at the transistor |
|---|---|
| CE | $\beta r_e$ (more exactly $(\beta+1)r_e$) |
| CB | $r_e$ |

### Phase relationship

{{fig p_ac_phase|CE amplifier: the output is amplified and **inverted** (180° phase shift), riding on the dc level $V_{CEQ}$.|68}}

## 18.3 CE fixed-bias configuration

{{fig c_ac_fixed|AC equivalent of the CE fixed-bias amplifier ($V_{CC}$ and capacitors replaced by shorts; $R_B$, $\beta r_e$, $\beta I_b$, $r_o$, $R_C$ all connected between the signal line and ground).|92}}

**Reading the picture:**
* **Input impedance:** the signal source sees $R_B$ and $\beta r_e$ in parallel: $\boxed{Z_i=R_B\parallel\beta r_e}$ ($\approx\beta r_e$ since $R_B\gg\beta r_e$).
* **Output impedance:** with the input source set to zero, $I_b=0$ so the current source is dead; what remains is $r_o$ and $R_C$ in parallel: $\boxed{Z_o=r_o\parallel R_C}$; if $r_o\ge10R_C$, $Z_o\approx R_C$.
* **Voltage gain:**
  **Step 1.** The input voltage is across $\beta r_e$: $V_i=I_b\,\beta r_e$, so $I_b=\dfrac{V_i}{\beta r_e}$.
  **Step 2.** The controlled current $\beta I_b$ flows down through $r_o\parallel R_C$, so $V_o=-\beta I_b\,(r_o\parallel R_C)$ (minus sign: the current flows from top to bottom through the load, so the output goes negative when $I_b$ increases).
  **Step 3.** Substitute $I_b$: $V_o=-\beta\dfrac{V_i}{\beta r_e}(r_o\parallel R_C)$.
  **Step 4.** $\beta$ cancels:
$$\boxed{A_v=\frac{V_o}{V_i}=-\frac{r_o\parallel R_C}{r_e}}\ \xrightarrow{r_o\ge10R_C}\ \boxed{A_v\approx-\frac{R_C}{r_e}}.$$
  The minus sign is the 180° phase reversal. (Class page 48 writes "$R_c/R_e$": it means the small $r_e$.)
* **Current gain:** $A_i=\dfrac{I_o}{I_i}=\dfrac{\beta I_b}{I_b}=\boxed{\beta}$ (when $R_B\gg\beta r_e$ and $r_o\gg R_C$; in general $A_i=\beta\dfrac{R_B}{R_B+\beta r_e}\dfrac{r_o}{r_o+R_C}$).

::: ex Example 18.1: Full ac analysis of the fixed-bias circuit
**Given:** the circuit of Example 17.1: $V_{CC}=12$ V, $R_B=240\ \text{k}\Omega$, $R_C=2.2\ \text{k}\Omega$, $\beta=50$; ignore $r_o$ (or take $r_o=50\ \text{k}\Omega$ as a second case).

**Find:** $r_e$, $Z_i$, $Z_o$, $A_v$, $A_i$.

**Step 1: the dc emitter current.** From Ex 17.1, $I_B=47.08\ \mu$A, so $I_E=(\beta+1)I_B=51\times47.08\ \mu\text{A}=2.40$ mA.
**Step 2: $r_e$.** $r_e=\dfrac{26\ \text{mV}}{2.40\ \text{mA}}=10.8\ \Omega$.
**Step 3: $\beta r_e$.** $50\times10.8=541\ \Omega$.
**Step 4: input impedance.** $Z_i=R_B\parallel\beta r_e=\dfrac{240\,000\times541}{240\,000+541}=540\ \Omega$.
**Step 5: output impedance.** $Z_o\approx R_C=2.2\ \text{k}\Omega$. (With $r_o=50$ k: $2.2\text{k}\parallel50\text{k}=2.11\ \text{k}\Omega$.)
**Step 6: voltage gain.** $A_v=-\dfrac{R_C}{r_e}=-\dfrac{2200}{10.8}=-203$. (With $r_o=50$ k: $-\dfrac{2107}{10.8}=-195$.)
**Step 7: current gain.** $A_i=\beta=50$.

**Answer:** $r_e=10.8\ \Omega$; $Z_i=540\ \Omega$; $Z_o=2.2\ \text{k}\Omega$; $A_v=-203$; $A_i=50$.

**What it means:** the amplifier makes the signal about 200 times larger and flips it upside-down; its input resistance is low (540 Ω), so it loads the source noticeably.
:::


## 18.4 CE self-bias (emitter-bias) configuration

Class p. 48 draws the circuit and asks two cases.

### Case 1: with the bypass capacitor $C_E$
$C_E$ shorts $R_E$ for ac, so the ac circuit is the same as fixed bias:
$$Z_i=R_B\parallel\beta r_e,\qquad Z_o=R_C\parallel r_o\approx R_C,\qquad A_v=-\frac{R_C}{r_e},\qquad A_i\approx\beta.$$

### Case 2: without the bypass capacitor

{{fig c_ac_unbypassed|AC equivalent without $C_E$: the emitter current $I_e=(\beta+1)I_b$ flows through $R_E$.|82}}

**Step 1: input voltage.** The signal $V_i$ is across $\beta r_e$ (carrying $I_b$) **plus** $R_E$ (carrying the emitter current $I_e=(\beta+1)I_b$):
$$V_i=I_b\beta r_e+I_eR_E=I_b\beta r_e+(\beta+1)I_bR_E.$$
**Step 2: impedance looking into the base.**
$$Z_b=\frac{V_i}{I_b}=\beta r_e+(\beta+1)R_E\approx\beta(r_e+R_E)\ \ (\approx\beta R_E\text{ if }R_E\gg r_e).$$
**Step 3:** $\boxed{Z_i=R_B\parallel Z_b}$, and $\boxed{Z_o=R_C}$ (for $r_o\ge10(R_C+R_E)$).
**Step 4: gain.** $I_b=V_i/Z_b$ and $V_o=-\beta I_bR_C=-\beta\dfrac{V_i}{Z_b}R_C$:
$$\boxed{A_v=-\frac{\beta R_C}{Z_b}=-\frac{R_C}{r_e+R_E}}\ \xrightarrow{R_E\gg r_e}\ \boxed{-\frac{R_C}{R_E}},\qquad A_i\approx\beta\ (R_B\gg Z_b).$$

::: kid Why does the bypass capacitor matter so much?
Without $C_E$, the emitter resistor is "in the way" of the signal, and the gain drops from $-R_C/r_e$ (a few hundred) to $-R_C/R_E$ (a few). With $C_E$ the signal skips over $R_E$ (while dc still enjoys the stability $R_E$ gives). **You get stability for dc and gain for ac.** That is the whole point of the bypass capacitor.
:::

::: ex Example 18.2: Your class numerical (self-bias, without and with $C_E$)
*For the self-bias network without $C_E$ (unbypassed) determine $r_e$, $Z_i$, $Z_o$, $A_v$, where $R_B=470\ \text{k}\Omega$, $\beta=120$, $R_C=2.2\ \text{k}\Omega$, $r_o=40\ \text{k}\Omega$, $R_E=0.56\ \text{k}\Omega$.*

**Given:** the dc supply is 20 V (implied by the given $I_B$).

**Step 1: dc base current.** $I_B=\dfrac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}$. Denominator: $470\ \text{k}+121\times0.56\ \text{k}=470+67.76=537.76\ \text{k}\Omega$. $I_B=\dfrac{19.3}{537\,760}=35.89\ \mu$A.
**Step 2: dc emitter current.** $I_E=(\beta+1)I_B=121\times35.89\ \mu\text{A}=4.343$ mA.
**Step 3: $r_e$.** $r_e=\dfrac{26\ \text{mV}}{4.343\ \text{mA}}=5.99\ \Omega$.
**Step 4: can we ignore $r_o$?** Test $r_o\ge10(R_C+R_E)$: $10\times(2.2+0.56)\ \text{k}=27.6\ \text{k}$, and $r_o=40\ \text{k}\ge27.6\ \text{k}$ ✓. Yes.
**Step 5: base-side impedance.** $Z_b\approx\beta(r_e+R_E)=120\times(5.99+560)=120\times565.99=67.9\ \text{k}\Omega$.
**Step 6: $Z_i$.** $Z_i=R_B\parallel Z_b=\dfrac{470\times67.92}{470+67.92}\ \text{k}=59.3\ \text{k}\Omega$.
**Step 7: $Z_o$.** $Z_o=R_C=2.2\ \text{k}\Omega$.
**Step 8: $A_v$.** $A_v=-\dfrac{\beta R_C}{Z_b}=-\dfrac{120\times2200}{67\,920}=-3.89$.

**Answer (without $C_E$):** $r_e=5.99\ \Omega$; $Z_i=59.3\ \text{k}\Omega$; $Z_o=2.2\ \text{k}\Omega$; $A_v=-3.89$.

**With $C_E$:** $A_v=-\dfrac{R_C}{r_e}=-\dfrac{2200}{5.99}=-367$. (Your page shows $-369.28$ from slightly different rounding of $r_e$.) The gain rose by a factor of about **95**: "a significant increase".
:::

## 18.5 CE voltage-divider bias

**With bypass:** $Z_i=R_1\parallel R_2\parallel\beta r_e$; $Z_o=R_C\parallel r_o\approx R_C$; $A_v=-R_C/r_e$.
**Without bypass:** $Z_b=\beta(r_e+R_E)$; $Z_i=R_1\parallel R_2\parallel Z_b$; $Z_o=R_C$; $A_v=-R_C/(r_e+R_E)\approx-R_C/R_E$.

::: ex Example 18.3: Divider bias, both cases
**Given:** the bias of Example 17.3: $R_1=82\ \text{k}$, $R_2=22\ \text{k}$, $R_C=5.6\ \text{k}$, $R_E=1.2\ \text{k}$, $\beta=50$, with $I_B=39.6\ \mu$A.

**Step 1:** $I_E=51\times39.6\ \mu\text{A}=2.02$ mA.
**Step 2:** $r_e=\dfrac{26}{2.02}=12.9\ \Omega$; $\beta r_e=50\times12.9=644\ \Omega$.
**Bypassed:**
**Step 3:** $Z_i=R_1\parallel R_2\parallel\beta r_e$: $R_1\parallel R_2=17.35\ \text{k}$; $17\,350\parallel644=\dfrac{17\,350\times644}{17\,350+644}=621\ \Omega$.
**Step 4:** $A_v=-\dfrac{5600}{12.9}=-434$; $Z_o\approx5.6\ \text{k}\Omega$.
**Unbypassed:**
**Step 5:** $Z_b=50\times(12.9+1200)=60.6\ \text{k}\Omega$.
**Step 6:** $Z_i=17.35\ \text{k}\parallel60.6\ \text{k}=\dfrac{17.35\times60.6}{17.35+60.6}=13.5\ \text{k}\Omega$.
**Step 7:** $A_v=-\dfrac{5600}{12.9+1200}=-4.62$.

**Answer:** bypassed: $Z_i=621\ \Omega$, $A_v=-434$. Unbypassed: $Z_i=13.5\ \text{k}\Omega$, $A_v=-4.62$.
:::

## 18.6 Emitter-follower (common-collector) configuration

{{fig c_ac_follower|AC equivalent of the emitter follower: the collector is at ac ground (hence "common collector"); the output is taken from the emitter across $R_E$.|82}}

**Input impedance.** As before: $Z_b=\beta r_e+(\beta+1)R_E\approx\beta(r_e+R_E)\approx\beta R_E$ and $\boxed{Z_i=R_B\parallel Z_b}$.

**Output impedance.** The current in the emitter: $I_b=V_{in}/Z_b$, so
$$I_e=(\beta+1)I_b=\frac{(\beta+1)V_{in}}{\beta r_e+(\beta+1)R_E}\approx\frac{V_{in}}{r_e+R_E}.$$
Looking back into the emitter we see $r_e$ (small) with $R_E$ to ground:
$$\boxed{Z_o=R_E\parallel r_e\approx r_e}\qquad(\text{very small}).$$

**Voltage gain.** $V_o=I_eR_E=\dfrac{R_E\,V_{in}}{R_E+r_e}$:
$$\boxed{A_v=\frac{V_o}{V_{in}}=\frac{R_E}{R_E+r_e}\approx1}.$$
The output is **in phase** with the input (no inversion): the emitter *follows* the base.

::: ex Example 18.4: Emitter follower
**Given:** the bias of Example 17.6: $R_B=240\ \text{k}$, $R_E=2\ \text{k}$, $\beta=90$, $I_E=4.16$ mA.

**Step 1:** $r_e=\dfrac{26}{4.16}=6.25\ \Omega$.
**Step 2:** $Z_b=90\times(6.25+2000)=90\times2006.25=180.6\ \text{k}\Omega$.
**Step 3:** $Z_i=240\ \text{k}\parallel180.6\ \text{k}=\dfrac{240\times180.6}{240+180.6}=103\ \text{k}\Omega$.
**Step 4:** $Z_o=2000\parallel6.25=\dfrac{2000\times6.25}{2006.25}=6.23\ \Omega$.
**Step 5:** $A_v=\dfrac{2000}{2000+6.25}=0.997$.

**Answer:** $Z_i=103\ \text{k}\Omega$; $Z_o=6.23\ \Omega$; $A_v=0.997$.
:::

**Use:** a **buffer**: high input impedance (does not load the source), very low output impedance (can drive a heavy load), voltage gain $\approx1$ but a large current gain.

## 18.7 Collector-feedback configuration

{{fig c_ac_collfb|AC equivalent: $R_{F1}$ appears across the input, $R_{F2}$ across the output (the junction of $R_{F1}$ and $R_{F2}$ is bypassed to ground by a capacitor).|92}}

From your class scan (with $r_o\ge10R_C$):
$$Z_i=R_{F1}\parallel\beta r_e,\qquad Z_o=R_C\parallel R_{F2}\parallel r_o\approx R_C\parallel R_{F2}.$$
**Gain, step by step.** Let $R'=r_o\parallel R_{F2}\parallel R_C$.
**Step 1.** $V_o=-\beta I_bR'$.
**Step 2.** $I_b=\dfrac{V_i}{\beta r_e}$.
**Step 3.** $V_o=-\beta\dfrac{V_i}{\beta r_e}R'$, so
$$\boxed{A_v=\frac{V_o}{V_i}=-\frac{r_o\parallel R_{F2}\parallel R_C}{r_e}}\ \xrightarrow{r_o\ge10R_C}\ -\frac{R_{F2}\parallel R_C}{r_e}.$$

::: ex Example 18.5: Collector feedback
**Given:** Example 17.5: $R_{F1}=91\ \text{k}$, $R_{F2}=110\ \text{k}$, $R_C=3.3\ \text{k}$, $\beta=75$, $I_B=35.5\ \mu$A.

**Step 1:** $I_E=76\times35.5\ \mu\text{A}=2.70$ mA; $r_e=\dfrac{26}{2.70}=9.64\ \Omega$.
**Step 2:** $\beta r_e=75\times9.64=723\ \Omega$; $Z_i=91\ \text{k}\parallel723=717\ \Omega$.
**Step 3:** $Z_o=3.3\ \text{k}\parallel110\ \text{k}=\dfrac{3.3\times110}{113.3}=3.20\ \text{k}\Omega$.
**Step 4:** $A_v=-\dfrac{3204}{9.64}=-332$.

**Answer:** $Z_i=717\ \Omega$; $Z_o=3.20\ \text{k}\Omega$; $A_v=-332$.
:::

## 18.8 Common-base configuration <span class="tag">extra</span>

(The model is in your slides; the results are the standard textbook ones.) $Z_i=R_E\parallel r_e\approx r_e$; $Z_o\approx R_C$; $A_v\approx\dfrac{R_C}{r_e}$ (**positive**, in phase); $A_i\approx-\alpha\approx-1$.

::: ex Example 18.6: Common base
**Given:** Example 17.7: $I_E=2.75$ mA, $R_E=1.2\ \text{k}$, $R_C=2.4\ \text{k}$.
**Step 1:** $r_e=26/2.75=9.45\ \Omega$.
**Step 2:** $Z_i=1200\parallel9.45=9.38\ \Omega$.
**Step 3:** $A_v=R_C/r_e=2400/9.45=254$.
**Answer:** $Z_i\approx9.4\ \Omega$ (very low); $A_v\approx254$ (positive).
:::

## 18.9 Hybrid equivalent model

The transistor is treated as a two-port network and described by its **hybrid ($h$) parameters**:
$$V_i=h_{11}I_i+h_{12}V_o,\qquad I_o=h_{21}I_i+h_{22}V_o.$$

| Parameter | Definition | Meaning | CE name |
|---|---|---|---|
| $h_{11}$ | $\dfrac{V_i}{I_i}\Big\vert _{V_o=0}$ | **input impedance** | $h_{ie}$ |
| $h_{12}$ | $\dfrac{V_i}{V_o}\Big\vert _{I_i=0}$ | **reverse voltage ratio** | $h_{re}$ |
| $h_{21}$ | $\dfrac{I_o}{I_i}\Big\vert _{V_o=0}$ | **forward current ratio** | $h_{fe}$ |
| $h_{22}$ | $\dfrac{I_o}{V_o}\Big\vert _{I_i=0}$ | **output admittance** | $h_{oe}$ |

{{fig c_hybrid|Hybrid model: input resistance $h_{ie}$, reverse-voltage source $h_{re}V_o$, current source $h_{fe}I_i$, output admittance $h_{oe}$ ($=1/r_o$). Usually $h_{re}$ is ignored.|78}}

**Link to the $r_e$ model** (class notes p. 53):
$$h_{ie}=\beta r_e,\qquad h_{fe}=\beta,\qquad h_{oe}=\frac1{r_o}.$$

### Fixed bias with the hybrid model (class p. 54)
$$\boxed{Z_i=R_B\parallel h_{ie}},\qquad\boxed{Z_o=\frac1{h_{oe}}\parallel R_C\approx R_C},\qquad\boxed{A_i=h_{fe}}.$$
$V_i=h_{ie}I_b$ and $V_o=-I_oZ_o=-h_{fe}I_b\left(\frac1{h_{oe}}\parallel R_C\right)$, so
$$\boxed{A_v=-\frac{h_{fe}R_C}{h_{ie}}}\quad\left(\text{exact: }-\frac{h_{fe}}{h_{ie}}\left(\tfrac1{h_{oe}}\parallel R_C\right)\right).$$
Self-bias (class p. 54 sketch): with the bypass capacitor it reduces to the same result. <span class="tag">extra</span> Without the bypass, replace $h_{ie}$ by $h_{ie}+(1+h_{fe})R_E$: $A_v=-\dfrac{h_{fe}R_C}{h_{ie}+(1+h_{fe})R_E}$.

::: ex Example 18.7: Hybrid-model amplifier
**Given:** $R_B=240\ \text{k}$, $R_C=2.2\ \text{k}$, $h_{ie}=1.5\ \text{k}$, $h_{fe}=100$, $h_{oe}=20\ \mu\text{S}$.

**Step 1: $1/h_{oe}$.** $1/(20\times10^{-6})=50\ \text{k}\Omega$.
**Step 2: $Z_i$.** $240\ \text{k}\parallel1.5\ \text{k}=\dfrac{240\times1.5}{241.5}=1.49\ \text{k}\Omega$.
**Step 3: $Z_o$.** $50\ \text{k}\parallel2.2\ \text{k}=\dfrac{50\times2.2}{52.2}=2.11\ \text{k}\Omega$.
**Step 4: $A_v$ (simple).** $-\dfrac{h_{fe}R_C}{h_{ie}}=-\dfrac{100\times2200}{1500}=-147$. (Exact, using $Z_o=2.11$ k: $-\dfrac{100\times2110}{1500}=-140.5$.)
**Step 5: $A_i$.** $h_{fe}=100$.

**Answer:** $Z_i=1.49\ \text{k}\Omega$; $Z_o=2.11\ \text{k}\Omega$; $A_v\approx-147$ ($-140$ exact); $A_i=100$.
:::

::: watch
@yt N5YIsvY5uBM | 4. h - Parameters Equivalent Circuit Model / π Model in Hindi / Tech Gurukul by Dinesh Arya | Tech Gurukul | Hindi | length not checked | Fast-track 25 of 35 · covers §18.1, 18.9 small-signal, h-parameter model · then solve: Example 18.7
:::

## 18.10 Every CE circuit with the $h$-parameter model (class notes 19-10-26)

*Class notes EDC 19-10-26, pp. 1–6.* Your class redid every circuit of §18.3–18.7 with the **hybrid model**. The method never changes:

1. Draw the ac equivalent (dc sources and capacitors → short circuits).
2. Replace the transistor by $h_{ie}$ (between base and emitter) and the dependent source $h_{fe}I_b$ (collector to emitter), with $1/h_{oe}$ across it ($h_{re}\approx0$).
3. Write $V_i$ in terms of $I_b$ to get $Z_b$, then $Z_i$; write $V_o$ in terms of $I_b$ to get $A_v$.

::: remember Translation between the two models
$h_{ie}=\beta r_e$, $h_{fe}=\beta$, $1/h_{oe}=r_o$. Every $h$-formula below becomes the $r_e$-formula of §18.3–18.7 when you put $h_{ie}=\beta r_e$ and $h_{fe}=\beta$ (and $1+h_{fe}\approx h_{fe}$).
:::

### (1) Fixed bias (class p. 1)

{{fig c_h_fixed|Fixed bias, hybrid model: $R_B$, $h_{ie}$, $h_{fe}I_b$, $1/h_{oe}$ and $R_C$ all sit between the signal line and ground.|92}}

$$Z_i=R_B\parallel h_{ie},\qquad Z_o=\frac1{h_{oe}}\parallel R_C\approx R_C,\qquad A_v=-\frac{h_{fe}}{h_{ie}}\left(\frac1{h_{oe}}\parallel R_C\right)\approx-\frac{h_{fe}R_C}{h_{ie}},\qquad A_i\approx h_{fe}.$$

**Derivation of $A_v$ (class p. 1):** $V_i=h_{ie}I_b$ and $V_o=-I_oZ_o=-h_{fe}I_b\left(\tfrac1{h_{oe}}\parallel R_C\right)$. Divide: $A_v=V_o/V_i=-\dfrac{h_{fe}}{h_{ie}}\left(\tfrac1{h_{oe}}\parallel R_C\right)$.

### (2) Self-bias (emitter bias)

**With bypass capacitor** (class p. 2): $C_E$ shorts $R_E$, so the circuit **is** the fixed-bias circuit. All four results are the same as (1).

**Without bypass ("un-bypassed")** (class pp. 2–3):

{{fig c_h_unbyp|Self-bias without $C_E$: $h_{ie}$ and $R_E$ are in series from base to ground, and the emitter current $(1+h_{fe})I_b$ flows through $R_E$.|90}}

**Step 1: input loop.** $V_i=h_{ie}I_b+I_eR_E=h_{ie}I_b+(1+h_{fe})I_bR_E$.
**Step 2: impedance looking into the base.**
$$Z_b=\frac{V_i}{I_b}=h_{ie}+(1+h_{fe})R_E\qquad\Rightarrow\qquad Z_i=R_B\parallel Z_b.$$
**Step 3: output.** $V_o=-I_cR_C=-h_{fe}I_bR_C$ (ignoring $h_{oe}$), so $Z_o=R_C$.
**Step 4: gain.**
$$A_v=\frac{V_o}{V_i}=\frac{-h_{fe}I_bR_C}{I_b\,[h_{ie}+(1+h_{fe})R_E]}=\boxed{-\frac{h_{fe}R_C}{h_{ie}+(1+h_{fe})R_E}}\approx-\frac{R_C}{R_E}.$$

::: kid Why $R_E$ looks $(1+h_{fe})$ times bigger
The base current is tiny, but the emitter current is $(1+h_{fe})$ times bigger and it all goes through $R_E$. Seen from the base, $R_E$ "pushes back" as if it were $(1+h_{fe})R_E$: a 1 kΩ emitter resistor looks like about 100 kΩ.
:::

### (3) Voltage-divider bias (class pp. 3–4)

**With bypass:** exactly like fixed bias, with $R_B$ replaced by $R_1\parallel R_2$:
$$Z_i=R_1\parallel R_2\parallel h_{ie},\qquad Z_o\approx R_C,\qquad A_v\approx-\frac{h_{fe}R_C}{h_{ie}}.$$

**Without bypass:**

{{fig c_h_vdiv_unbyp|Divider bias without $C_E$: same as the un-bypassed self-bias circuit with $R_B\to R_1\parallel R_2$.|90}}

$V_b=I_bh_{ie}+(I_b+h_{fe}I_b)R_E$, so
$$Z_b=h_{ie}+(1+h_{fe})R_E,\qquad Z_i=R_1\parallel R_2\parallel Z_b,\qquad Z_o=R_C,\qquad A_v=-\frac{h_{fe}R_C}{h_{ie}+(1+h_{fe})R_E}.$$

### (4) Emitter follower (class pp. 4–5)

{{fig c_h_follower|Emitter follower: collector at ac ground; the output is the emitter voltage across $R_E$.|90}}

**Step 1: input.** $V_i=h_{ie}I_b+(I_b+h_{fe}I_b)R_E$, so $Z_b=h_{ie}+(1+h_{fe})R_E$ and $Z_i=R_B\parallel Z_b$ (large).
**Step 2: emitter current.** $I_e=(1+h_{fe})I_b=(1+h_{fe})\dfrac{V_i}{Z_b}=\dfrac{V_i(1+h_{fe})}{h_{ie}+(1+h_{fe})R_E}\approx\dfrac{V_i}{R_E+h_{ie}/h_{fe}}$ (divide top and bottom by $h_{fe}$).
**Step 3: what that means.** The emitter behaves as if a source $V_i$ drives $R_E$ through a small resistor $h_{ie}/h_{fe}$:

{{fig c_h_follower_out|Equivalent seen from the emitter: $V_i$ in series with $h_{ie}/h_{fe}$, feeding $R_E$.|62}}

**Step 4: output impedance.** $Z_o=R_E\parallel\dfrac{h_{ie}}{h_{fe}}$ (very small).
**Step 5: gain, by the voltage-divider rule.** $V_o=\dfrac{R_EV_i}{R_E+h_{ie}/h_{fe}}$, so
$$A_v=\frac{R_E}{R_E+h_{ie}/h_{fe}}\approx1\quad(\text{because }R_E\gg h_{ie}/h_{fe}).$$

::: flag Class p. 4: a crossed-out first try
The first attempt on p. 4 ($Z_i=R_B\parallel h_{ie}$, $Z_o=R_E\parallel1/h_{oe}$) is struck out in your notes, and rightly so: $R_E$ is **not** bypassed, so it must appear in $Z_b$. Use the p. 5 results above.
:::

### (5) Collector dc-feedback (class pp. 6–7)

The feedback resistor is split into $R_{F1}$ and $R_{F2}$ with a capacitor from their junction to ground. For ac, $R_{F1}$ appears from base to ground and $R_{F2}$ from collector to ground.

{{fig c_h_collfb|Collector dc feedback, hybrid model: $R_{F1}$ across the input, $R_{F2}$ across the output.|95}}

$$Z_i=R_{F1}\parallel h_{ie},\qquad Z_o=R_{F2}\parallel R_C\parallel\frac1{h_{oe}}\approx R_{F2}\parallel R_C.$$
With $I_b=V_i/h_{ie}$ and $V_o=-I_oZ_o=-h_{fe}I_b\left(R_{F2}\parallel R_C\parallel\tfrac1{h_{oe}}\right)$:
$$A_v=-\frac{h_{fe}}{h_{ie}}\left(R_{F2}\parallel R_C\parallel\frac1{h_{oe}}\right)\approx-\frac{h_{fe}\,(R_{F2}\parallel R_C)}{h_{ie}}.$$

::: flag Class p. 7: a label slip
The last line on p. 7 reads $A_v\approx-h_{fe}(R_{E2}\parallel R_2)/h_{ie}$. It should be $R_{F2}\parallel R_C$, exactly as in the line above it.
:::

### Summary table ($h$-parameter results)

| Circuit | $Z_b$ | $Z_i$ | $Z_o$ | $A_v$ |
|---|---|---|---|---|
| Fixed bias / self-bias with $C_E$ | $h_{ie}$ | $R_B\parallel h_{ie}$ | $R_C\parallel1/h_{oe}$ | $-h_{fe}R_C/h_{ie}$ |
| Self-bias without $C_E$ | $h_{ie}+(1+h_{fe})R_E$ | $R_B\parallel Z_b$ | $R_C$ | $-h_{fe}R_C/Z_b$ |
| Divider with $C_E$ | $h_{ie}$ | $R_1\parallel R_2\parallel h_{ie}$ | $R_C$ | $-h_{fe}R_C/h_{ie}$ |
| Divider without $C_E$ | $h_{ie}+(1+h_{fe})R_E$ | $R_1\parallel R_2\parallel Z_b$ | $R_C$ | $-h_{fe}R_C/Z_b$ |
| Emitter follower | $h_{ie}+(1+h_{fe})R_E$ | $R_B\parallel Z_b$ | $R_E\parallel h_{ie}/h_{fe}$ | $R_E/(R_E+h_{ie}/h_{fe})\approx1$ |
| Collector dc feedback | $h_{ie}$ | $R_{F1}\parallel h_{ie}$ | $R_{F2}\parallel R_C$ | $-h_{fe}(R_{F2}\parallel R_C)/h_{ie}$ |

::: ex Example 18.8: Self-bias with and without $C_E$ ($h$-model)
**Given:** $R_B=470$ kΩ, $R_C=2.2$ kΩ, $R_E=0.56$ kΩ, $h_{ie}=1.2$ kΩ, $h_{fe}=100$ ($h_{oe}$ ignored).
**Find:** $Z_i$, $Z_o$, $A_v$ (a) without $C_E$, (b) with $C_E$.
**Formula:** $Z_b=h_{ie}+(1+h_{fe})R_E$, $Z_i=R_B\parallel Z_b$, $A_v=-h_{fe}R_C/Z_b$.

**(a) Step 1:** $Z_b=1.2+101\times0.56=1.2+56.56=57.76$ kΩ.
**Step 2:** $Z_i=470\parallel57.76=\dfrac{470\times57.76}{527.76}=51.4$ kΩ.
**Step 3:** $A_v=-\dfrac{100\times2.2}{57.76}=-3.81$; $Z_o=R_C=2.2$ kΩ.
**(b) Step 4:** with $C_E$, $Z_i=470\parallel1.2=\dfrac{470\times1.2}{471.2}=1.20$ kΩ and $A_v=-\dfrac{100\times2.2}{1.2}=-183$.

**Answer:** (a) $Z_i=51.4$ kΩ, $A_v=-3.81$; (b) $Z_i=1.20$ kΩ, $A_v=-183$; $Z_o=2.2$ kΩ in both.
**What it means:** removing $C_E$ cuts the gain about 48 times but raises $Z_i$ about 43 times and makes the gain almost independent of the transistor ($\approx-R_C/R_E=-3.9$).
:::

::: ex Example 18.9: Divider bias, both cases ($h$-model)
**Given:** $R_1=56$ kΩ, $R_2=8.2$ kΩ, $R_C=6.8$ kΩ, $R_E=1.5$ kΩ, $h_{ie}=2.5$ kΩ, $h_{fe}=90$.

**Step 1:** $R_1\parallel R_2=\dfrac{56\times8.2}{64.2}=7.15$ kΩ.
**Bypassed. Step 2:** $Z_i=7.15\parallel2.5=\dfrac{7.15\times2.5}{9.65}=1.85$ kΩ. **Step 3:** $A_v=-\dfrac{90\times6.8}{2.5}=-245$.
**Un-bypassed. Step 4:** $Z_b=2.5+91\times1.5=139$ kΩ. **Step 5:** $Z_i=7.15\parallel139=\dfrac{7.15\times139}{146.15}=6.80$ kΩ. **Step 6:** $A_v=-\dfrac{90\times6.8}{139}=-4.40$.

**Answer:** bypassed $Z_i=1.85$ kΩ, $A_v=-245$; un-bypassed $Z_i=6.80$ kΩ, $A_v=-4.40$; $Z_o=6.8$ kΩ.
:::

::: ex Example 18.10: Emitter follower ($h$-model)
**Given:** $R_B=220$ kΩ, $R_E=3.3$ kΩ, $h_{ie}=1$ kΩ, $h_{fe}=100$.

**Step 1:** $Z_b=1+101\times3.3=334.3$ kΩ.
**Step 2:** $Z_i=220\parallel334.3=\dfrac{220\times334.3}{554.3}=132.7$ kΩ.
**Step 3:** $h_{ie}/h_{fe}=1000/100=10\ \Omega$, so $Z_o=3300\parallel10=\dfrac{3300\times10}{3310}=9.97\ \Omega$.
**Step 4:** $A_v=\dfrac{3300}{3300+10}=0.997$.

**Answer:** $Z_i=133$ kΩ (high), $Z_o\approx10\ \Omega$ (very low), $A_v=0.997$ (≈1, no inversion). That is why the follower is used as a **buffer**.
:::

::: ex Example 18.11: Collector dc feedback ($h$-model)
**Given:** $R_{F1}=120$ kΩ, $R_{F2}=68$ kΩ, $R_C=3$ kΩ, $h_{ie}=1.5$ kΩ, $h_{fe}=140$, $h_{oe}=20\ \mu$S.

**Step 1:** $Z_i=120\parallel1.5=\dfrac{120\times1.5}{121.5}=1.48$ kΩ.
**Step 2:** $1/h_{oe}=50$ kΩ. $R_{F2}\parallel R_C=\dfrac{68\times3}{71}=2.87$ kΩ, then $2.87\parallel50=\dfrac{2.87\times50}{52.87}=2.72$ kΩ $=Z_o$.
**Step 3:** $A_v=-\dfrac{140\times2.72}{1.5}=-254$ (ignoring $h_{oe}$: $-\dfrac{140\times2.87}{1.5}=-268$).

**Answer:** $Z_i=1.48$ kΩ; $Z_o=2.72$ kΩ; $A_v\approx-254$.
:::

::: watch
@yt DgJIvWnYHhA | 8. Approximate Analysis of CE Amplifier using h-parameter in Hindi by Dinesh Arya | Tech Gurukul | Hindi | length not checked | Fast-track 26 of 35 · covers §18.10 CE analysis with h-parameters · then solve: Examples 18.1, 18.3, 18.8, 18.9
:::


## 18.11 Summary of amplifier behaviour

| | CE | CB | CC (emitter follower) |
|---|---|---|---|
| $Z_i$ | medium ($\beta r_e$) | **very low** ($r_e$) | **high** ($\approx\beta R_E$) |
| $Z_o$ | medium-high ($R_C$) | high ($R_C$) | **very low** ($\approx r_e$) |
| $A_v$ | **large, negative** ($-R_C/r_e$) | large, positive | $\approx1$ |
| $A_i$ | $\beta$ | $\approx1$ | $\approx\beta+1$ |
| Phase | **180°** | 0° | 0° |

## 18.12 Practice

::: try Questions for Chapter 18
1. Give the four steps to obtain the ac equivalent of a transistor amplifier.
2. Fixed bias with $V_{CC}=15$ V, $R_B=470\ \text{k}$, $R_C=3.3\ \text{k}$, $\beta=100$ (Question 1 of Chapter 17). Find $r_e$, $Z_i$, $Z_o$, $A_v$ (ignore $r_o$).
3. Self-bias: $V_{CC}=12$ V, $R_B=330\ \text{k}$, $R_C=2.2\ \text{k}$, $R_E=470\ \Omega$, $\beta=100$ (Question 2 of Chapter 17). Find $A_v$ (a) without and (b) with a bypass capacitor.
4. Emitter follower: $I_E=2$ mA, $R_E=1\ \text{k}$, $R_B=100\ \text{k}$, $\beta=100$. Find $Z_i$, $Z_o$, $A_v$.
5. Hybrid model: $h_{ie}=1.2\ \text{k}$, $h_{fe}=120$, $R_B=470\ \text{k}$, $R_C=2\ \text{k}$. Find $Z_i$, $A_v$, $A_i$.
6. Explain why $r_e$ is a **dc** quantity, and why the CE amplifier inverts the signal.
7. $V_A=100$ V, $I_{CQ}=2$ mA. Find $r_o$.
8. ($h$-model, class 19-10-26) Divider bias: $R_1=82$ kΩ, $R_2=22$ kΩ, $R_C=5.6$ kΩ, $R_E=1.2$ kΩ, $h_{ie}=1.8$ kΩ, $h_{fe}=110$. Find $Z_i$ and $A_v$ with and without $C_E$.
9. ($h$-model) Emitter follower: $R_B=270$ kΩ, $R_E=2.2$ kΩ, $h_{ie}=0.9$ kΩ, $h_{fe}=120$. Find $Z_i$, $Z_o$, $A_v$.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

1. Set all dc sources to zero and replace them by short circuits.
2. Replace all capacitors by short circuits.
3. Remove all elements bypassed by those shorts.
4. Redraw the network in a convenient form.
</details>

<details markdown="1"><summary>Solution 2</summary>

**Step 1: dc base current** (from Solution 1 of Ch. 17): $I_B=\dfrac{15-0.7}{470\ \text{k}}=30.4\ \mu$A.
**Step 2:** $I_E=101\times30.4\ \mu\text{A}=3.07$ mA.
**Step 3:** $r_e=\dfrac{26}{3.07}=8.47\ \Omega$; $\beta r_e=847\ \Omega$.
**Step 4:** $Z_i=470\ \text{k}\parallel847\ \Omega=\dfrac{470\,000\times847}{470\,847}=845\ \Omega$.
**Step 5:** $Z_o=R_C=3.3\ \text{k}\Omega$.
**Step 6:** $A_v=-\dfrac{R_C}{r_e}=-\dfrac{3300}{8.47}=-390$.

**Answer:** $r_e=8.47\ \Omega$; $Z_i\approx845\ \Omega$; $Z_o=3.3\ \text{k}\Omega$; $A_v=-390$.
</details>

<details markdown="1"><summary>Solution 3</summary>

**Step 1:** from Ch. 17: $I_B=29.9\ \mu$A, so $I_E=101\times29.9\ \mu\text{A}=3.02$ mA and $r_e=\dfrac{26}{3.02}=8.6\ \Omega$.
**(a) Without $C_E$:**
**Step 2:** $Z_b=\beta(r_e+R_E)=100\times(8.6+470)=47.9\ \text{k}\Omega$.
**Step 3:** $A_v=-\dfrac{\beta R_C}{Z_b}=-\dfrac{100\times2200}{47\,900}=-4.59$ (equivalently $-\dfrac{R_C}{r_e+R_E}=-\dfrac{2200}{478.6}=-4.6$).
**(b) With $C_E$:**
**Step 4:** $A_v=-\dfrac{R_C}{r_e}=-\dfrac{2200}{8.6}=-256$.

**Answer:** (a) $A_v\approx-4.6$; (b) $A_v\approx-256$.
</details>

<details markdown="1"><summary>Solution 4</summary>

**Step 1:** $r_e=\dfrac{26}{2}=13\ \Omega$.
**Step 2:** $Z_b=\beta(r_e+R_E)=100\times1013=101.3\ \text{k}\Omega$.
**Step 3:** $Z_i=R_B\parallel Z_b=100\ \text{k}\parallel101.3\ \text{k}=\dfrac{100\times101.3}{201.3}=50.3\ \text{k}\Omega$.
**Step 4:** $Z_o=R_E\parallel r_e=\dfrac{1000\times13}{1013}=12.8\ \Omega$.
**Step 5:** $A_v=\dfrac{R_E}{R_E+r_e}=\dfrac{1000}{1013}=0.987$.

**Answer:** $Z_i=50.3\ \text{k}\Omega$; $Z_o=12.8\ \Omega$; $A_v=0.987$.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** $Z_i=R_B\parallel h_{ie}=470\ \text{k}\parallel1.2\ \text{k}=\dfrac{470\times1.2}{471.2}=1.197\ \text{k}\Omega$.
**Step 2:** $A_v=-\dfrac{h_{fe}R_C}{h_{ie}}=-\dfrac{120\times2000}{1200}=-200$.
**Step 3:** $A_i=h_{fe}=120$.
</details>

<details markdown="1"><summary>Solution 6</summary>

**$r_e$ is a dc quantity** because $r_e=26\ \text{mV}/I_E$ uses the **dc** emitter current at the Q-point; changing the bias changes $r_e$ (the diode's ac resistance depends on where you bias it).
**Inversion:** when the input rises, $I_B$ and $I_C$ rise, so the drop $I_CR_C$ across the collector resistor increases and the collector voltage $V_C=V_{CC}-I_CR_C$ **falls**. Output moves opposite to input: 180° phase shift.
</details>

<details markdown="1"><summary>Solution 7</summary>

**Formula:** $r_o\approx V_A/I_{CQ}$.
**Step 1.** $r_o=\dfrac{100\ \text{V}}{2\times10^{-3}\ \text{A}}=50\,000\ \Omega$.

**Answer:** **50 kΩ**.
</details>

<details markdown="1"><summary>Solution 8</summary>

**Step 1:** $R_1\parallel R_2=\dfrac{82\times22}{104}=17.35$ kΩ.
**With $C_E$. Step 2:** $Z_i=17.35\parallel1.8=\dfrac{17.35\times1.8}{19.15}=1.63$ kΩ. **Step 3:** $A_v=-\dfrac{110\times5.6}{1.8}=-342$.
**Without $C_E$. Step 4:** $Z_b=1.8+111\times1.2=135$ kΩ. **Step 5:** $Z_i=17.35\parallel135=\dfrac{17.35\times135}{152.35}=15.4$ kΩ. **Step 6:** $A_v=-\dfrac{110\times5.6}{135}=-4.56$.

**Answer:** with $C_E$: 1.63 kΩ, −342; without: 15.4 kΩ, −4.56.
</details>

<details markdown="1"><summary>Solution 9</summary>

**Step 1:** $Z_b=0.9+121\times2.2=267.1$ kΩ.
**Step 2:** $Z_i=270\parallel267.1=\dfrac{270\times267.1}{537.1}=134$ kΩ.
**Step 3:** $h_{ie}/h_{fe}=900/120=7.5\ \Omega$; $Z_o=2200\parallel7.5=\dfrac{2200\times7.5}{2207.5}=7.47\ \Omega$.
**Step 4:** $A_v=\dfrac{2200}{2200+7.5}=0.997$.

**Answer:** $Z_i\approx134$ kΩ, $Z_o\approx7.5\ \Omega$, $A_v\approx0.997$.
</details>
:::
