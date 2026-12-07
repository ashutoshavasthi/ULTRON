# Chapter 25: FET small-signal (ac) analysis

*Class notes EDC End Notes, pp. 17–20 · source follower, common gate and E-MOSFET amplifiers: Boylestad Ch. 8 (tagged extra) · FET Construction and Analysis pp. 60–61*

::: words
| Word / symbol | Plain meaning |
|---|---|
| $g_m$ | transconductance at the Q-point: ac drain current per volt of ac gate–source voltage |
| $g_{m0}$ | $g_m$ at $V_{GS}=0$: $2I_{DSS}/\vert V_P\vert $ |
| $y_{fs}$ | data-sheet name for $g_m$ ("forward transfer admittance") |
| $r_d$ | ac drain (output) resistance $=1/y_{os}$ |
| $y_{os}$ | data-sheet output admittance (µS) |
| $V_{gs}$ | ac gate-to-source voltage (lower-case subscripts = ac) |
| FET ac model | open circuit between G and S, a current source $g_mV_{gs}$ from D to S, and $r_d$ across it |
| Bypassed / unbypassed $R_S$ | $R_S$ shorted for ac by $C_S$ / not shorted |
| Source follower | common-drain amplifier: output at the source, gain ≈ 1 |
:::

::: kid A voltage-controlled tap
For small wiggles, the FET is simply "a tap controlled by the gate voltage": every millivolt of $V_{gs}$ lets $g_m$ milliamps-per-volt of extra current through the drain. The gate draws no current at all, so the input looks like an **open circuit**. That is the whole FET ac model: an open gate, a current source $g_mV_{gs}$, and the leak resistance $r_d$. Put that into the circuit, and the gain is "current × resistance": $A_v=-g_m\times(\text{resistance at the drain})$.
:::

## 25.1 The FET ac model (class p. 17)

### Transconductance

From Shockley's equation (Chapter 22):

$$g_m=\frac{\Delta I_D}{\Delta V_{GS}}=\frac{2I_{DSS}}{|V_P|}\left(1-\frac{V_{GS}}{V_P}\right),\qquad g_{m0}=\frac{2I_{DSS}}{|V_P|},\qquad\boxed{g_m=g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)=g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}}$$

For an **E-MOSFET**, differentiate $I_D=k(V_{GS}-V_T)^2$ instead: $g_m=2k(V_{GS}-V_T)$ <span class="tag">extra</span>.

### Input and output impedance

$$Z_i=\infty\ \Omega\ (\text{gate draws no current}),\qquad Z_o=r_d=\frac1{y_{os}},\qquad r_d=\frac{\Delta V_{DS}}{\Delta I_D}\Big|_{V_{GS}\text{ const}}.$$

{{fig c_fet_model|FET ac equivalent circuit (class p. 17): G–S open ($Z_i=\infty$), $V_{gs}$ controls the source $g_mV_{gs}$ from D to S, with $r_d$ in parallel.|60}}

The model is the same for JFETs, D-MOSFETs and E-MOSFETs; only the formula for $g_m$ changes. Compare the BJT: the FET has no $h_{ie}$ (input open) and the source is voltage-controlled.

## 25.2 Common-source fixed bias (class p. 18)

{{fig c_fetac_fixed|CS fixed bias and its ac equivalent: $R_G$ across the input; $g_mV_{gs}$, $r_d$ and $R_D$ in parallel at the output; $V_{gs}=V_i$.|98}}

* **Input:** $V_i=V_{gs}$; the signal sees only $R_G$: $\boxed{Z_i=R_G}$.
* **Output:** with $V_i=0$, $V_{gs}=0$ and the source is open: $\boxed{Z_o=r_d\parallel R_D}$ ($\approx R_D$ if $r_d\ge10R_D$).
* **Gain:** $V_o=-g_mV_{gs}(r_d\parallel R_D)$, so

$$\boxed{A_v=\frac{V_o}{V_i}=-g_m(r_d\parallel R_D)}\ \approx-g_mR_D\ \ (r_d\ge10R_D).$$

The minus sign is a **180° phase shift**, as in the CE amplifier. The class also notes $A_i=\infty$ because $I_G=0$ (in practice $A_i=-A_vZ_i/R_L$, very large).

::: ex Example 25.1: CS fixed bias (continuing Example 23.1)
**Given:** Q-point $V_{GS}=-2$ V, $I_D=5.625$ mA; $I_{DSS}=10$ mA, $V_P=-8$ V; $y_{os}=40\ \mu$S; $R_G=1$ MΩ; $R_D=2$ kΩ. **Find:** $g_m$, $r_d$, $Z_i$, $Z_o$, $A_v$.

**Step 1:** $g_{m0}=\dfrac{2\times10}{8}=2.5$ mS; $g_m=2.5(1-\tfrac{2}{8})=1.875$ mS.
**Step 2:** $r_d=1/40\ \mu=25$ kΩ.
**Step 3:** $Z_i=1$ MΩ; $Z_o=25\parallel2=1.85$ kΩ.
**Step 4:** $A_v=-1.875\times1.85=-3.47$ (ignoring $r_d$: $-1.875\times2=-3.75$).

**Answer:** $Z_i=1$ MΩ, $Z_o=1.85$ kΩ, $A_v=-3.47$. **Meaning:** FET gains are modest (a BJT at 5 mA would have $g_m\approx200$ mA/V), but the input impedance is enormous.
:::

::: watch
@yt Sp2HC47Amgc | JFET Amplifiers - 02 Common Source Amp Configurations | ElectronX Lab | English | length not checked | video 38 of 43, for §25.2 Common-source fixed bias (class p. 18)
:::

## 25.3 Common-source self-bias (class p. 19)

### Bypassed $R_S$

$C_S$ shorts $R_S$ for ac, so the source is at ac ground: the result is **the same as fixed bias** (class: "same as fixed bias"):

$$Z_i=R_G,\qquad Z_o=r_d\parallel R_D,\qquad A_v=-g_m(r_d\parallel R_D).$$

### Unbypassed $R_S$

{{fig c_fetac_self_unbyp|Self-bias with $R_S$ not bypassed: $R_S$ is in the source lead, so it carries $I_D$ and reduces $V_{gs}$ below $V_i$.|90}}

Now $V_{gs}=V_i-I_DR_S$ (negative feedback). Writing KCL at the drain with $r_d$ included gives (class p. 19)

$$\boxed{A_v=\frac{V_o}{V_i}=-\frac{g_mR_D}{1+g_mR_S+\dfrac{R_D+R_S}{r_d}}}\ \approx-\frac{g_mR_D}{1+g_mR_S}\quad(r_d\ge10(R_D+R_S)),$$

$$Z_i=R_G,\qquad Z_o\approx R_D\quad(r_d\ge10R_D).$$

**Derivation (with $r_d=\infty$):** $I_d=g_mV_{gs}$ and $V_{gs}=V_i-I_dR_S$, so $I_d=g_m(V_i-I_dR_S)$ → $I_d=\dfrac{g_mV_i}{1+g_mR_S}$; then $V_o=-I_dR_D$ gives the approximate formula. The factor $1+g_mR_S$ is the **loss of gain** caused by not bypassing $R_S$, exactly like $R_E$ in the BJT.

::: ex Example 25.2: Self-bias with and without $C_S$ (continuing Example 23.2)
**Given:** $I_{DSS}=8$ mA, $V_P=-6$ V, Q-point $V_{GS}=-2.59$ V; $R_D=3.3$ kΩ, $R_S=1$ kΩ, $R_G=1$ MΩ, $r_d=50$ kΩ. **Find:** $A_v$ with and without $C_S$.

**Step 1:** $g_{m0}=\dfrac{2\times8}{6}=2.67$ mS; $g_m=2.67(1-\tfrac{2.59}{6})=1.52$ mS.
**Step 2 (bypassed):** $r_d\parallel R_D=50\parallel3.3=3.10$ kΩ; $A_v=-1.52\times3.10=-4.69$.
**Step 3 (unbypassed):** $A_v=-\dfrac{1.52\times3.3}{1+1.52\times1+\dfrac{4.3}{50}}=-\dfrac{5.00}{2.60}=-1.92$.

**Answer:** $-4.7$ with $C_S$, $-1.9$ without. $Z_i=1$ MΩ in both cases.
:::

## 25.4 Common-source voltage-divider bias (class p. 20)

{{fig c_fetac_vdiv|Divider bias with $R_S$ bypassed: $R_1$ and $R_2$ appear in parallel across the input; the output is the same as fixed bias.|92}}

With $C_S$ present, the ac circuit is the fixed-bias circuit with $R_G$ replaced by $R_1\parallel R_2$:

$$Z_i=R_1\parallel R_2,\qquad Z_o=r_d\parallel R_D,\qquad A_v=-g_m(r_d\parallel R_D).$$

Without $C_S$ use the unbypassed formula of §25.3 with $Z_i=R_1\parallel R_2$.

::: ex Example 25.3: Divider bias (continuing Example 23.4)
**Given:** $I_{DSS}=8$ mA, $V_P=-4$ V, $V_{GS}=-1.8$ V; $R_1=2.1$ MΩ, $R_2=270$ kΩ, $R_D=2.4$ kΩ, $R_S$ bypassed, $r_d=50$ kΩ.

**Step 1:** $g_{m0}=\dfrac{16}{4}=4$ mS; $g_m=4(1-\tfrac{1.8}{4})=2.2$ mS.
**Step 2:** $Z_i=2.1\text{ M}\parallel270\text{ k}=239$ kΩ.
**Step 3:** $Z_o=50\parallel2.4=2.29$ kΩ.
**Step 4:** $A_v=-2.2\times2.29=-5.03$ ($-5.28$ ignoring $r_d$).

**Answer:** $Z_i=239$ kΩ, $Z_o=2.29$ kΩ, $A_v\approx-5.0$.
:::

## 25.5 Source follower (common drain) <span class="tag">extra</span>

{{fig c_fetac_follower|Source follower: drain at ac ground, output at the source across $R_S$.|92}}

$V_{gs}=V_i-V_o$ and $V_o=g_mV_{gs}(r_d\parallel R_S)$. Solving:

$$A_v=\frac{g_m(r_d\parallel R_S)}{1+g_m(r_d\parallel R_S)}\ (<1,\ \text{in phase}),\qquad Z_i=R_G,\qquad Z_o=R_S\parallel r_d\parallel\frac1{g_m}.$$

::: ex Example 25.4: Source follower
**Given:** $g_m=2.2$ mS, $r_d=40$ kΩ, $R_S=2.2$ kΩ, $R_G=1$ MΩ.

**Step 1:** $r_d\parallel R_S=2.085$ kΩ; $g_m(r_d\parallel R_S)=4.59$.
**Step 2:** $A_v=\dfrac{4.59}{5.59}=0.821$.
**Step 3:** $1/g_m=455\ \Omega$; $Z_o=2085\parallel455=373\ \Omega$.

**Answer:** $A_v=0.82$, $Z_i=1$ MΩ, $Z_o=373\ \Omega$: a buffer, like the emitter follower.
:::

::: watch
@yt dTjFiXTwgRo | JFET Amplifiers - 03 Common Drain Amp Configuration | ElectronX Lab | English | length not checked | video 39 of 43, for §25.5 Source follower (common drain) extra
:::

## 25.6 Common gate <span class="tag">extra</span>

{{fig c_fetac_cg|Common gate: gate at ac ground, input at the source. The input sees $R_S$ in parallel with about $1/g_m$.|92}}

$$Z_i\approx R_S\parallel\frac1{g_m},\qquad Z_o=R_D\parallel r_d\approx R_D,\qquad A_v\approx+g_mR_D\ (\text{in phase}).$$

(Exact, with $r_d$: $Z_i=R_S\parallel\dfrac{r_d+R_D}{1+g_mr_d}$, $A_v=\dfrac{(g_mr_d+1)R_D}{r_d+R_D}$.)

::: ex Example 25.5: Common gate
**Given:** $g_m=2.2$ mS, $R_S=1.1$ kΩ, $R_D=3.6$ kΩ, $r_d$ large.

**Step 1:** $Z_i=1100\parallel455=322\ \Omega$. **Step 2:** $A_v=2.2\times3.6=7.92$. **Step 3:** $Z_o\approx3.6$ kΩ.

**Answer:** $Z_i\approx322\ \Omega$ (low, like the CB amplifier), $A_v\approx+7.9$.
:::

## 25.7 E-MOSFET drain-feedback amplifier <span class="tag">extra</span>

For the feedback-biased E-MOSFET of Example 24.5 ($k=0.24$ mA/V², $V_{GS}=6.41$ V, $V_T=3$ V, $R_F=10$ MΩ, $R_D=2$ kΩ, $r_d=50$ kΩ):

**Step 1:** $g_m=2k(V_{GS}-V_T)=2\times0.24\times3.41=1.64$ mS.
**Step 2:** $r_d\parallel R_D=1.92$ kΩ; $A_v=-g_m(R_F\parallel r_d\parallel R_D)=-1.64\times1.92=-3.15$.
**Step 3:** $Z_i=\dfrac{R_F+r_d\parallel R_D}{1+g_m(r_d\parallel R_D)}=\dfrac{10\text{ M}}{4.15}=2.41$ MΩ (Miller-reduced, cf. Chapter 26); $Z_o\approx1.92$ kΩ.

## 25.8 Summary (FET vs BJT)

| Circuit | $Z_i$ | $Z_o$ | $A_v$ | BJT analogue |
|---|---|---|---|---|
| CS fixed / bypassed self / bypassed divider | $R_G$ or $R_1\parallel R_2$ | $r_d\parallel R_D$ | $-g_m(r_d\parallel R_D)$ | $-h_{fe}R_C/h_{ie}$ |
| CS unbypassed $R_S$ | $R_G$ | $\approx R_D$ | $-\dfrac{g_mR_D}{1+g_mR_S+(R_D+R_S)/r_d}$ | $-R_C/R_E$ |
| Source follower | $R_G$ | $R_S\parallel r_d\parallel1/g_m$ | $\dfrac{g_mR_S'}{1+g_mR_S'}\approx1$ | emitter follower |
| Common gate | $R_S\parallel1/g_m$ | $R_D$ | $+g_mR_D$ | common base |

## 25.9 Practice

::: try Questions for Chapter 25
1. Draw the FET ac model and state $Z_i$ and $Z_o$. Derive $g_m=g_{m0}\sqrt{I_D/I_{DSS}}$.
2. CS fixed bias: $I_{DSS}=12$ mA, $V_P=-4$ V, $V_{GS}=-1.5$ V, $r_d=40$ kΩ, $R_D=3$ kΩ, $R_G=1$ MΩ. Find $g_m$, $Z_o$, $A_v$.
3. Derive $A_v=-g_mR_D/(1+g_mR_S)$ for an unbypassed self-bias stage ($r_d=\infty$).
4. Self-bias: $g_m=2$ mS, $R_D=4.7$ kΩ, $R_S=1$ kΩ, $r_d=\infty$. Find $A_v$ with and without $C_S$.
5. Divider bias: $R_1=1$ MΩ, $R_2=330$ kΩ, $g_m=3$ mS, $R_D=2.2$ kΩ, $r_d=60$ kΩ, $R_S$ bypassed. Find $Z_i$, $Z_o$, $A_v$.
6. Source follower: $g_m=4$ mS, $R_S=1$ kΩ, $r_d=\infty$. Find $A_v$ and $Z_o$.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

See §25.1: $Z_i=\infty$, $Z_o=r_d$. With $I_D=I_{DSS}(1-V_{GS}/V_P)^2$, $1-V_{GS}/V_P=\sqrt{I_D/I_{DSS}}$, so $g_m=g_{m0}(1-V_{GS}/V_P)=g_{m0}\sqrt{I_D/I_{DSS}}$.
</details>

<details markdown="1"><summary>Solution 2</summary>

**Step 1:** $g_{m0}=24/4=6$ mS; $g_m=6(1-1.5/4)=3.75$ mS.
**Step 2:** $Z_o=40\parallel3=2.79$ kΩ.
**Step 3:** $A_v=-3.75\times2.79=-10.5$.

**Answer:** 3.75 mS, 2.79 kΩ, −10.5.
</details>

<details markdown="1"><summary>Solution 3</summary>

See the derivation in §25.3.
</details>

<details markdown="1"><summary>Solution 4</summary>

With $C_S$: $A_v=-2\times4.7=-9.4$. Without: $A_v=-\dfrac{9.4}{1+2\times1}=-3.13$.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** $Z_i=\dfrac{1000\times330}{1330}=248$ kΩ. **Step 2:** $Z_o=60\parallel2.2=2.12$ kΩ. **Step 3:** $A_v=-3\times2.12=-6.37$.

**Answer:** 248 kΩ, 2.12 kΩ, −6.4.
</details>

<details markdown="1"><summary>Solution 6</summary>

**Step 1:** $g_mR_S=4$; $A_v=4/5=0.8$. **Step 2:** $1/g_m=250\ \Omega$; $Z_o=1000\parallel250=200\ \Omega$.

**Answer:** 0.8, 200 Ω.
</details>
:::
