# Chapter 27: The lab: BJT characteristics and rectifiers

*Sources: your three circuit photos (two BC547 set-ups and a hand-drawn "self-bias with bypass capacitor") · lab sheets: BJT CB and CE Configuration · EDC Lab Manual: Rectifier with and without filter (experiments 3 and 4)*

::: words
| Word / symbol | Plain meaning |
|---|---|
| BC547 | a small silicon NPN transistor in a 3-legged plastic (TO-92) case |
| Characteristic | a graph showing how one quantity depends on another |
| Input characteristic | $I_B$ against $V_{BE}$ at fixed $V_{CE}$ |
| Output characteristic | $I_C$ against $V_{CE}$ at fixed $I_B$ |
| $V_{BB}$, $V_{CC}$ | variable supplies for the base and collector circuits |
| $R_B$ | resistor in the base circuit (100 kΩ) that limits base current |
| $R_C$ | resistor in the collector circuit (1 kΩ) |
| µA meter, mA meter | ammeters for the (small) base and (larger) collector currents |
| $V_{BE}$, $V_{CE}$ | voltmeters across base–emitter and collector–emitter |
| $\beta_{dc}$, $\beta_{ac}$ | $I_C/I_B$ at a point; $\Delta I_C/\Delta I_B$ between two curves |
| $r_i$, $r_o$ | dynamic input and output resistance from the slopes |
:::

::: kid What are we actually doing?
In lectures the transistor is a symbol and some equations. In the lab we **measure** it. We turn two knobs (an input voltage and an output voltage), read three or four meters, and draw two graphs showing how the transistor really behaves. These are the same curves used for the load lines in Chapters 16–17.
:::

## 27.1 The transistor: BC547

The BC547 is a small-signal **NPN silicon** transistor. <span class="tag">extra</span> Typical data (check your data sheet): $V_{CEO}\approx45$ V, $I_{C,max}\approx100$ mA, power about 500 mW, $h_{FE}$ from about 110 to 800 depending on the suffix letter. With the flat face towards you and the legs down, the pins are usually **C – B – E** from left to right. **Always confirm the pin-out on the data sheet before wiring.**

## 27.2 Circuit 1 (photo 1): output characteristic with a fixed base current

{{fig c_lab_bc547|Photo 2 redrawn: the standard CE characteristics test bench with four meters (µA, $V_{BE}$, mA, $V_{CE}$). Both $V_{BB}$ and $V_{CC}$ are variable supplies.|92}}

Photo 1 is the simplest version of the same experiment: a **fixed 5 V source $V_1$** feeds the base through **$R_1$ (470 kΩ or 1 MΩ)**, and a **variable 0–15 V supply $V_2$** feeds the collector through **$R_2=1\ \text{k}\Omega$**, with an **mA meter** in the collector path and a **voltmeter** across the transistor.

::: ex Example 27.1: The base current in photo 1
**Given:** $V_1=5$ V, $V_{BE}=0.7$ V, $R_1=470\ \text{k}\Omega$ or $1\ \text{M}\Omega$.

**Formula:** $I_B=\dfrac{V_1-V_{BE}}{R_1}$.

**Step 1:** voltage across $R_1$: $5-0.7=4.3$ V.
**Step 2 ($R_1=470\ \text{k}\Omega$):** $I_B=\dfrac{4.3}{470\,000}=9.15\ \mu$A.
**Step 3 ($R_1=1\ \text{M}\Omega$):** $I_B=\dfrac{4.3}{1\,000\,000}=4.3\ \mu$A.
**Step 4: expected collector current** (say $\beta=200$): $9.15\ \mu\text{A}\times200=1.83$ mA and $4.3\ \mu\text{A}\times200=0.86$ mA.

**Answer:** $I_B=9.15\ \mu$A and $4.3\ \mu$A: two curves of the output family.
:::

**Procedure:** sweep $V_2$ from 0 to 15 V and record $I_C$ (mA) and $V_{CE}$ (V). $I_C$ rises steeply for $V_{CE}$ below about 0.3 V (saturation) then flattens in the active region at $I_C\approx\beta I_B$. The load line of the 1 kΩ resistor is $V_{CE}=V_2-I_C\times1\ \text{k}\Omega$.

## 27.3 Circuit 2 (photo 2): full input and output characteristics

Components: $R_B=100\ \text{k}\Omega$ (protects the base), $R_C=1\ \text{k}\Omega$, a **µA meter** in the base circuit, an **mA meter** in the collector circuit, voltmeters for $V_{BE}$ and $V_{CE}$, and two variable supplies $V_{BB}$ and $V_{CC}$.

### A. Input characteristic ($I_B$ against $V_{BE}$ at constant $V_{CE}$)
1. Set $V_{CC}$ so that $V_{CE}$ has a fixed value (say 0 V first, then 5 V). Keep readjusting $V_{CC}$ so $V_{CE}$ stays fixed (the meter reads $V_{CE}$ **at the transistor**, not the supply).
2. Increase $V_{BB}$ in steps; note $V_{BE}$ (V) and $I_B$ (µA) each time.
3. Plot $I_B$ (y) against $V_{BE}$ (x): a diode-like curve with a knee at 0.6–0.7 V.
4. **Dynamic input resistance:** $r_i=\dfrac{\Delta V_{BE}}{\Delta I_B}$ at constant $V_{CE}$ (from the steep part).

### B. Output characteristic ($I_C$ against $V_{CE}$ at constant $I_B$)
1. Set $V_{BB}$ to give a chosen $I_B$ (say 20 µA); keep $I_B$ constant.
2. Vary $V_{CC}$ (0 → 12 V); note $V_{CE}$ and $I_C$.
3. Repeat for $I_B=40,60,80\ \mu$A.
4. Plot $I_C$ (y) against $V_{CE}$ (x): a family of curves like the figure in Chapter 16.
5. **Output resistance:** $r_o=\dfrac{\Delta V_{CE}}{\Delta I_C}$ at constant $I_B$ (reciprocal of the slope; large). **AC current gain:** $\beta_{ac}=\dfrac{\Delta I_C}{\Delta I_B}$ at constant $V_{CE}$. **DC gain:** $\beta_{dc}=I_C/I_B$.

::: ex Example 27.2: Calculating $\beta$ and $r_o$ from readings
**Given (hypothetical readings):** at $V_{CE}=5$ V: $I_B=20\ \mu$A gives $I_C=4.0$ mA and $I_B=40\ \mu$A gives $I_C=8.2$ mA. On the $I_B=20\ \mu$A curve, $V_{CE}=4$ V gives $I_C=3.95$ mA and $V_{CE}=10$ V gives $I_C=4.10$ mA.

**Step 1: $\beta_{dc}$ at $I_B=20\ \mu$A.** $\dfrac{4.0\ \text{mA}}{20\ \mu\text{A}}=200$.
**Step 2: $\beta_{ac}$.** $\dfrac{\Delta I_C}{\Delta I_B}=\dfrac{8.2-4.0\ \text{mA}}{40-20\ \mu\text{A}}=\dfrac{4.2\ \text{mA}}{20\ \mu\text{A}}=210$.
**Step 3: $r_o$.** $\dfrac{\Delta V_{CE}}{\Delta I_C}=\dfrac{10-4\ \text{V}}{4.10-3.95\ \text{mA}}=\dfrac{6}{0.15\ \text{mA}}=40\ \text{k}\Omega$.

**Answer:** $\beta_{dc}=200$, $\beta_{ac}=210$, $r_o=40\ \text{k}\Omega$.
:::

### Points to remember
* **Never** connect the base to a supply without $R_B$ (the base current would destroy the transistor).
* Keep $I_C$ below the rated maximum; watch the power $V_{CE}I_C$.
* Meters have their own resistance: use the µA meter in the base circuit only.

## 27.4 The hand-drawn circuit (photo 3): self-bias with bypass capacitor

The sketch shows an NPN transistor with **$R_B$ from $V_{CC}$ to the base**, **$R_C$ in the collector**, an **input coupling capacitor $C_b$**, an **output coupling capacitor $C_c$** and **$R_E$ in parallel with a bypass capacitor $C_e$**. It is exactly the circuit of §17.2 (dc) and §18.4 Case 1 (ac, bypassed). Your labels "N P N" and "c, b, e" mark the layers and terminals.

* **DC:** capacitors are open, so $I_B=\dfrac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}$ and $V_{CE}=V_{CC}-I_C(R_C+R_E)$.
* **AC:** $C_e$ shorts $R_E$, so $Z_i=R_B\parallel\beta r_e$, $Z_o\approx R_C$, $A_v=-R_C/r_e$.

## 27.5 Lab sheet: BJT in common-base configuration

*Lab sheet "BJT CB and CE Configuration", part 1.*

**Aim:** to obtain the input and output (V–I) characteristics of a BJT (BC547) in the common-base configuration and to plot them.

**Apparatus:** BC547; two resistors ($R_E=1$ kΩ and $R_C=1$ kΩ); two moving-coil (MC) ammeters (mA); two MC voltmeters; two regulated power supplies (0–30 V); breadboard; connecting wires.

{{fig c_lab_cb|CB test bench: the emitter supply drives $I_E$ through $R_E$ (mA meter) with $V_{EB}$ measured; the collector supply drives $I_C$ through $R_C$ (mA meter) with $V_{CB}$ measured. The base is common.|96}}

**Theory.** In CB the **base is common** to the input (emitter) and output (collector). The E–B junction is forward-biased and the C–B junction reverse-biased. The **input characteristic** is $I_E$ against $V_{EB}$ at constant $V_{CB}$; it looks like a forward-biased diode curve. The **output (collector) characteristic** is $I_C$ against $V_{CB}$ at constant $I_E$.

**Formulas (from the sheet):**

$$r_i=\frac{\Delta V_{EB}}{\Delta I_E}\ (\Omega),\qquad h_{ob}=\frac{\Delta I_C}{\Delta V_{CB}}\ (\text{mho}),\qquad \alpha=\frac{\Delta I_C}{\Delta I_E},\qquad A_v=\frac{\Delta V_{CB}}{\Delta V_{EB}}.$$

**Procedure:** (1) identify E, B, C and wire the circuit; (2) keep $V_{CB}$ constant (0 V, then 25 V), vary the emitter supply and note $V_{EB}$, $I_E$; (3) keep $I_E$ constant (5, 10, 15 mA), vary $V_{CB}$ and note $V_{CB}$, $I_C$; (4) repeat for other settings; (5) plot.

{{fig p_cb_char|Model graphs. Left: CB input characteristics for $V_{CB}=0$ and 25 V (a larger $V_{CB}$ shifts the curve slightly left: Early effect). Right: CB output characteristics; $I_C\approx I_E$ and almost flat in the active region; $I_C$ reaches zero only when $V_{CB}$ is made slightly negative (saturation).|98}}

**Design (sheet).** BC547: $I_{C(max)}=100$ mA. Choose $I_C$ at 10–50 % of that, say 15 mA. With a 15 V maximum supply setting, $R_C=15/15\text{ mA}=1$ kΩ; $I_E\approx I_C=15$ mA, $R_E=15/15\text{ mA}=1$ kΩ: the values on the sheet.

::: remember Inference points for CB (the sheet asks for at least 8)
1. The input curve resembles a forward-biased diode; conduction starts near $V_{EB}\approx0.6$ V.
2. The input resistance is **very low** (tens of ohms), since a small $\Delta V_{EB}$ gives a large $\Delta I_E$.
3. Increasing $V_{CB}$ shifts the input curve slightly to the left (base-width modulation).
4. In the active region $I_C\approx I_E$: the current gain $\alpha$ is slightly less than 1 (about 0.98–0.99).
5. The output curves are almost horizontal: the output resistance is **very high** (MΩ), $h_{ob}$ very small.
6. $I_C$ flows even at $V_{CB}=0$; it falls to zero only when the C–B junction is forward-biased (negative $V_{CB}$): saturation region.
7. With $I_E=0$ only the tiny leakage $I_{CBO}$ flows: cut-off region.
8. CB gives voltage gain but no current gain; low $Z_i$ and high $Z_o$ make it useful as a current buffer and at high frequencies ($f_\alpha\gg f_\beta$, Chapter 26).
:::

## 27.6 Lab sheet: BJT in common-emitter configuration

*Lab sheet part 2. The bench is the one of §27.3 (figure there), with $R_B=1$ kΩ and $R_C=1$ kΩ on the sheet.*

**Aim:** to obtain the input and output characteristics of a BJT in CE configuration.

**Formulas (from the sheet):**

$$r_i=\frac{\Delta V_{BE}}{\Delta I_B},\qquad h_{oe}=\frac{\Delta I_C}{\Delta V_{CE}},\qquad \beta=\frac{\Delta I_C}{\Delta I_B},\qquad A_v=\frac{\Delta V_{CE}}{\Delta V_{BE}}.$$

**Design (sheet).** Choose $I_C$ (10–50 % of 100 mA); $R_C=V_{max}/I_C$; with $h_{FE}$ from the data sheet $I_B=I_C/\beta$; then $R_B$. The sheet notes that $R_B$ "may have large variations since large variations in transistor gain β". (The sheet's line "$R_B$ = maximum RPS voltage / collector current $I_E$" should read "/ base current $I_B$".)

::: remember Inference points for CE
1. The input curve is diode-like, but $I_B$ rises **less steeply** than $I_E$ in CB: the input resistance of CE is **higher** (kΩ).
2. Increasing $V_{CE}$ shifts the input curve to the right (fewer carriers recombine in the base: Early effect).
3. Below the **knee voltage** (a few tenths of a volt) $I_C$ rises quickly with $V_{CE}$: saturation region.
4. Above the knee, $I_C$ is almost constant and set by $I_B$: active region, $I_C\approx\beta I_B$.
5. The curves slope slightly upwards: finite output resistance $r_o=1/h_{oe}$ (tens of kΩ), lower than CB.
6. Equal steps of $I_B$ give roughly equal spacing of the curves: β is nearly constant (but grows at high $I_C$ and with temperature).
7. Even with $I_B=0$ a small $I_{CEO}=(\beta+1)I_{CBO}$ flows: cut-off.
8. CE gives both current and voltage gain (largest power gain), with a 180° phase shift: the most used configuration.
:::

::: watch
@yt EjUTM4IEy0U | Lec-59 Input & Output Characteristics of common Emitter Configuration / EDC / R K Classes / Hindi / | R K Classes | Hindi | length not checked | video 43 of 43, for §27.6 Lab sheet: BJT in common-emitter configuration
:::

## 27.7 Rectifiers with and without filter (Lab manual, experiments 3 and 4)

**Aim:** to examine the input and output waveforms of half-wave and full-wave rectifiers, with and without a capacitor filter, and to find the ripple factor and load regulation.

**Apparatus:** digital multimeter; transformer 6 V–0–6 V; diodes 1N4007 (1 for HWR, 2 for FWR); capacitor 100 µF or 470 µF; decade resistance box (load); breadboard; CRO with probes.

{{fig c_lab_hwr|Half-wave rectifier without filter: one half of the 6–0–6 V secondary, diode 1N4007, load $R_L$ (decade box), multimeter across $R_L$.|86}}

{{fig c_lab_hwr_c|Half-wave rectifier with capacitor filter $C$ across $R_L$.|86}}

{{fig c_lab_fwr|Centre-tapped full-wave rectifier without filter: $D_1$ conducts on the positive half-cycle, $D_2$ on the negative; the current through $R_L$ is always in the same direction.|86}}

{{fig c_lab_fwr_c|Full-wave rectifier with capacitor filter.|86}}

**Theory** (also Chapter 14 and Chapter 15): transformer coupling steps the voltage down and **isolates** the circuit from the mains (safety). HWR efficiency is 40.6 %, FWR 81.2 %.

| Quantity | HWR | FWR (centre-tap) |
|---|---|---|
| $V_{dc}$ | $V_m/\pi$ | $2V_m/\pi$ |
| $V_{rms}$ (load) | $V_m/2$ | $V_m/\sqrt2$ |
| Ripple factor, no filter | $\sqrt{(V_{rms}/V_{dc})^2-1}=1.21$ | $0.482$ |
| Ripple factor, C filter | $\dfrac{1}{2\sqrt3fCR_L}$ | $\dfrac{1}{4\sqrt3fCR_L}$ |
| Ripple frequency | 50 Hz | 100 Hz |
| PIV | $V_m$ | $2V_m$ |
| % Regulation | $\dfrac{V_{NL}-V_{FL}}{V_{FL}}\times100$ | same |

### Expected readings (6 V–0–6 V transformer, $R_L=1$ kΩ, 50 Hz) <span class="tag">extra</span>

The secondary half-winding is 6 V rms, so $V_m=6\sqrt2=8.49$ V (ignoring the 0.7 V diode drop).

| Reading | HWR, no C | FWR, no C | HWR, 100 µF | HWR, 470 µF | FWR, 100 µF | FWR, 470 µF |
|---|---|---|---|---|---|---|
| $V_{dc}$ (V) | 2.70 | 5.40 | ≈7.71 | ≈8.31 | ≈8.08 | ≈8.40 |
| $V_{ac}$ on DMM (V) | 3.27 | 2.61 | — | — | — | — |
| Ripple factor γ | 1.21 | 0.482 | 0.058 | 0.012 | 0.029 | 0.006 |

($V_{dc}$ with C from $V_{dc}\approx V_m/(1+1/2fCR_L)$ for HWR and $V_m/(1+1/4fCR_L)$ for FWR. Subtract about 0.7 V for the real diode drop.)

{{fig p_lab_ripple|Theoretical ripple factors for the six lab cases: the capacitor reduces γ by a factor of 20–100, and full-wave halves it again.|64}}

**Practical ripple factor:** $\gamma=V_{ac}/V_{dc}$, where $V_{ac}$ is the multimeter's ac reading and $V_{dc}$ its dc reading across $R_L$.

::: flag Lab manual: four slips
1. **FWR ripple "0.812"** (p. 44): the ripple factor of a full-wave rectifier is $\sqrt{\left(\dfrac{V_m/\sqrt2}{2V_m/\pi}\right)^2-1}=\sqrt{1.2337-1}=0.482$. The number 0.812 is the FWR **efficiency** (81.2 %).
2. **HWR "$V_m=2V_{rms}$, ($V_{rms}$ = output ac voltage)"** (p. 41): for the half-wave *output* $V_{rms}=V_m/2$ is right, but the multimeter's ac range reads only the ac *component* (3.27 V here), not the full rms (4.24 V). Find $V_m$ from the transformer: $V_m=\sqrt2\times$(secondary rms reading).
3. **Capacitor "100 µF / 470 µF"** works, but the ripple formulas $1/(2\sqrt3fCR)$ assume $X_C\ll R_L$; with $R_L$ below about 200 Ω and 100 µF the approximation becomes poor.
4. **Regulation:** "first full load should be applied and then decremented" means start at the **smallest** $R_L$ (largest current) and increase $R_L$ towards no-load.
:::

**Precautions:** identify the primary and secondary of the transformer carefully; check every diode's polarity; for regulation, apply full load first and then reduce it in steps.

## 27.8 Viva questions

::: try Questions for Chapter 27
1. Why do we use $R_B=100\ \text{k}\Omega$ in the base circuit?
2. Why is $V_{BE}$ about 0.6–0.7 V?
3. What does the nearly flat part of the output curves tell you?
4. How is $\beta$ obtained from the curves?
5. Why must $V_{CE}$ be kept constant while plotting the input characteristic?
6. In photo 1, $R_1=680\ \text{k}\Omega$. What is $I_B$?
7. (CB lab) Why is the input resistance of CB lower than that of CE?
8. (CB lab) Readings at $V_{CB}=5$ V: $V_{EB}$ changes from 0.70 V to 0.74 V while $I_E$ changes from 4 mA to 8 mA. Find $r_i$. If $I_C$ changes from 3.94 mA to 7.90 mA, find $\alpha$.
9. What is the PIV of a half-wave and of a centre-tapped full-wave rectifier?
10. What is TUF, and what are its values for HWR and FWR?
11. What is the output frequency of a bridge rectifier on 50 Hz mains?
12. Define ripple and ripple factor. How does the capacitor improve it?
13. If one diode of the centre-tapped FWR is reversed, what waveform appears?
14. Does rectification change the frequency of the waveform?
15. Why is a transformer used in the rectifier circuit?
16. Can a rectifier designed in India (230 V, 50 Hz) be used in the USA (110 V, 60 Hz)?
17. In the lab, $V_{NL}=8.4$ V and $V_{FL}=7.7$ V. Find the % regulation.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

The base–emitter junction is a forward-biased diode: without a series resistor, a small change in $V_{BB}$ causes a huge $I_B$. $R_B$ limits $I_B$ and lets a coarse voltage source set a fine current.
</details>

<details markdown="1"><summary>Solution 2</summary>

It is the forward voltage of the silicon base–emitter diode (the knee of its characteristic).
</details>

<details markdown="1"><summary>Solution 3</summary>

In the active region $I_C\approx\beta I_B$ almost independently of $V_{CE}$: the transistor acts as a current source controlled by $I_B$. The small slope is the Early effect ($1/r_o$).
</details>

<details markdown="1"><summary>Solution 4</summary>

$\beta_{dc}=I_C/I_B$ at a point, or $\beta_{ac}=\Delta I_C/\Delta I_B$ between two neighbouring curves at fixed $V_{CE}$ (see Example 27.2).
</details>

<details markdown="1"><summary>Solution 5</summary>

$I_B$ depends slightly on $V_{CE}$. Fixing $V_{CE}$ isolates the $I_B$–$V_{BE}$ relationship.
</details>

<details markdown="1"><summary>Solution 6</summary>

**Step 1.** $I_B=\dfrac{V_1-V_{BE}}{R_1}=\dfrac{5-0.7}{680\,000}=\dfrac{4.3}{680\,000}=6.32\times10^{-6}$ A.
**Answer:** **6.3 µA**.
</details>

<details markdown="1"><summary>Solution 7</summary>

In CB the input current is the large emitter current $I_E$; in CE it is the small base current $I_B=I_E/(\beta+1)$. For the same $\Delta V$, $\Delta I_E$ is about β times $\Delta I_B$, so $r_i(\text{CB})\approx r_e$ (tens of Ω) while $r_i(\text{CE})\approx\beta r_e$ (kΩ).
</details>

<details markdown="1"><summary>Solution 8</summary>

$r_i=\dfrac{0.04}{4\text{ mA}}=10\ \Omega$. $\alpha=\dfrac{7.90-3.94}{8-4}=\dfrac{3.96}{4}=0.99$.
</details>

<details markdown="1"><summary>Solution 9</summary>

HWR: $V_m$. Centre-tapped FWR: $2V_m$ (bridge: $V_m$).
</details>

<details markdown="1"><summary>Solution 10</summary>

Transformer utilisation factor = dc power delivered ÷ ac VA rating of the secondary. HWR 0.287; centre-tapped FWR 0.693; bridge 0.812.
</details>

<details markdown="1"><summary>Solution 11</summary>

100 Hz (twice the mains frequency).
</details>

<details markdown="1"><summary>Solution 12</summary>

Ripple is the ac component left in the rectified output; $\gamma=V_{ac,rms}/V_{dc}$. The capacitor charges to near $V_m$ and discharges only slowly through $R_L$ between peaks, so the output varies much less ($\gamma=1/(2\sqrt3fCR_L)$ for HWR).
</details>

<details markdown="1"><summary>Solution 13</summary>

Both diodes then conduct on the same half-cycle and short the secondary through the centre tap on that half-cycle (large current, diode/transformer damage); on the other half nothing conducts. Never reverse one diode.
</details>

<details markdown="1"><summary>Solution 14</summary>

The HWR output repeats at the input frequency (50 Hz); the FWR output repeats at twice the frequency (100 Hz).
</details>

<details markdown="1"><summary>Solution 15</summary>

To step the voltage down (or up) to the needed level and to isolate the circuit from the mains for safety. A centre-tapped transformer is also part of the FWR circuit itself.
</details>

<details markdown="1"><summary>Solution 16</summary>

Not directly: the output would be about half (110/230) because the transformer ratio is fixed. The 60 Hz frequency is harmless (slightly better filtering). A transformer with the correct primary rating is needed.
</details>

<details markdown="1"><summary>Solution 17</summary>

$\%R=\dfrac{8.4-7.7}{7.7}\times100=9.1\%$.
</details>
:::

# Chapter 28: One-page formula sheet {.chap}

::: words
Every symbol here is explained in Chapter 0 and at the top of its own chapter. Quick reminders: $I_m$ or $I_{max}$ = **peak** current; $V_m$ = **peak** voltage; "dc" = **average**; $\eta$ has three meanings (diode: 1 or 2; UJT: stand-off ratio; rectifier: efficiency); $\gamma$ = ripple factor; $\parallel$ = in parallel with.
:::

## Diodes
| Quantity | Formula |
|---|---|
| Thermal voltage | $V_T=T/11600\approx26$ mV (300 K) |
| Diode equation | $I=I_0(e^{V/\eta V_T}-1)$; Ge $\eta=1$, Si $\eta=2$ |
| Temperature | $I_{02}=I_{01}2^{(T_2-T_1)/10}$; cut-in voltage falls as $T$ rises |
| Static / dynamic resistance | $R_{dc}=V/I$; $r_{ac}=\Delta V/\Delta I=\eta V_T/I$ |
| Transition capacitance | $C_T=K/(V_B-V)^n$ |
| Diffusion capacitance | $C_D=\tau I/(\eta V_T)$ |
| Zener | $P=V_ZI_Z$; $I_{ZM}=P_{ZM}/V_Z$; $r_Z=\Delta V_Z/\Delta I_Z$; $V_Z'=V_Z+I_Zr_Z$; $R_S=\dfrac{V_{in,min}-V_Z}{I_{Z,min}+I_{L,max}}$ |
| Tunnel diode | $R_n=-\Delta V/\Delta I$ (10–200 Ω); $I_P/I_V$: Ge ≈ 6, GaAs ≈ 10 |
| LED | $R_S=(V_S-V_F)/I_F$; $E=1240/\lambda$ (eV; $\lambda$ in nm) |

## Special devices
| | |
|---|---|
| SCR | 4 layers PNPN; states: forward blocking, forward conducting, reverse blocking; off when $I<I_H$; $V_{dc}=\frac{V_m}{2\pi}(1+\cos\alpha)$ |
| TRIAC | 5 layers; two SCRs in inverse-parallel; 4 trigger modes; $V_{DRM},I_{DRM},V_{RRM},I_{RRM},V_{TM},I_H$ |
| DIAC | 2-terminal; breakover about 30 V; triggers TRIAC |
| UJT | $\eta=\dfrac{R_{B1}}{R_{B1}+R_{B2}}$ (0.4–0.85); $V_P=\eta V_{BB}(+V_D)$; $T=R_EC_E\ln\dfrac{1}{1-\eta}$; $f=1/T$ |
| Photodiode | reverse-biased, $I\propto$ light; $\lambda_c\approx1240/E_g$; $R=\eta_q\lambda(\mu\text{m})/1.24$ |

## Semiconductor physics
| | |
|---|---|
| Conductivity | $\sigma=(n\mu_n+p\mu_p)q$; $\rho=1/\sigma$; intrinsic $\sigma_i=qn_i(\mu_n+\mu_p)$ |
| Mass action | $np=n_i^2$; N: $n\approx N_D$, $p=n_i^2/N_D$; P: $p\approx N_A$, $n=n_i^2/N_A$ |
| Carriers | $n=N_ce^{-(E_c-E_F)/kT}$; $p=N_ve^{-(E_F-E_v)/kT}$ |
| Fermi level | intrinsic $\frac{E_c+E_v}{2}-\frac{kT}{2}\ln\frac{N_c}{N_v}$; N: $E_c-kT\ln\frac{N_c}{N_D}$; P: $E_v+kT\ln\frac{N_v}{N_A}$ |
| $n_i$ against $T$ | $n_i^2=A_0T^3e^{-E_{G0}/kT}$ |
| Drift / diffusion | $J_n=qn\mu_nE$; $J_p=qp\mu_pE$; $J_p=-qD_p\,dp/dx$; $J_n=qD_n\,dn/dx$ |
| Einstein; diffusion length | $D/\mu=kT/q=V_T$; $L=\sqrt{D\tau}$ |
| Junction | $V_0=V_T\ln\frac{N_AN_D}{n_i^2}$; $W=\left[\frac{2\varepsilon V_0}{q}\frac{N_A+N_D}{N_AN_D}\right]^{1/2}$; $N_A\vert x_1\vert =N_Dx_2$; $W\propto\sqrt{V_0+V_R}$ |

## Rectifiers
| | HWR | CT FWR | Bridge |
|---|---|---|---|
| $I_{dc}$ | $I_m/\pi$ | $2I_m/\pi$ | $2I_m/\pi$ |
| $V_{dc}$ | $V_m/\pi$ | $2V_m/\pi$ | $2V_m/\pi$ |
| $I_{rms}$ | $I_m/2$ | $I_m/\sqrt2$ | $I_m/\sqrt2$ |
| PIV | $V_m$ | $2V_m$ | $V_m$ |
| $\eta_{max}$ | 40.6 % | 81.2 % | 81.2 % |
| $\gamma=\sqrt{K_f^2-1}$ | 1.21 | 0.482 | 0.482 |
| $I_m$ | $\frac{V_m}{R_f+R_L}$ | $\frac{V_m}{R_f+R_L}$ | $\frac{V_m}{2R_f+R_L}$ |

## Filters (full-wave; $\omega=2\pi f$)
| | |
|---|---|
| L | $\gamma=\dfrac{2}{3\sqrt2}\dfrac{R_L}{\sqrt{R_L^2+4\omega^2L^2}}\to\dfrac{R_L}{3\sqrt2\,\omega L}$ |
| C | $\gamma=\dfrac{1}{4\sqrt3fCR_L}=\dfrac{2890}{CR_L}$ (50 Hz; $C$ in µF) |
| LC | $\gamma=\dfrac{\sqrt2}{3}\dfrac{1}{4\omega^2LC}=\dfrac{1.194}{LC}$ (50 Hz; $L$ in H, $C$ in µF) |
| π | $\gamma=\sqrt2\dfrac{X_{C1}X_{C2}}{R_L(X_L+X_{C2})}\to\dfrac{\sqrt2}{8\omega^3LC_1C_2R_L}$; $V_{dc}=V_m-\frac{I_{dc}}{4fC_1}-I_{dc}(R_S+R_f+R_{ch})$ |
| Regulation | $\%=\dfrac{R_{series}}{R_L}\times100$ |
| Reactances | $X_L=\omega L$; $X_C=\dfrac{1}{\omega C}$ (at the ripple frequency use $2\omega$) |

## BJT DC
| | |
|---|---|
| Basics | $I_C=\beta I_B$; $I_E=(\beta+1)I_B$; $V_{BE}=0.7$ V; $\alpha=\beta/(\beta+1)$ |
| Fixed | $I_B=\frac{V_{CC}-V_{BE}}{R_B}$; $V_{CE}=V_{CC}-I_CR_C$; $I_{C,sat}=V_{CC}/R_C$ |
| Emitter | $I_B=\frac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}$; $V_{CE}=V_{CC}-I_C(R_C+R_E)$ |
| Divider exact | $R_{Th}=R_1\parallel R_2$; $E_{Th}=\frac{R_2V_{CC}}{R_1+R_2}$; $I_B=\frac{E_{Th}-V_{BE}}{R_{Th}+(\beta+1)R_E}$ |
| Divider approx ($\beta R_E\ge10R_2$) | $V_B=\frac{R_2V_{CC}}{R_1+R_2}$; $V_E=V_B-0.7$; $I_E=V_E/R_E$ |
| Collector feedback | $I_B=\frac{V_{CC}-V_{BE}}{R_F+\beta(R_C+R_E)}$ |
| Follower | $I_B=\frac{V_{EE}-V_{BE}}{R_B+(\beta+1)R_E}$; $V_{CE}=V_{EE}-I_ER_E$ |
| CB | $I_E=\frac{V_{EE}-V_{BE}}{R_E}$; $V_{CE}=V_{EE}+V_{CC}-I_E(R_C+R_E)$; $V_{CB}=V_{CC}-I_CR_C$ |

## BJT AC
| | |
|---|---|
| Parameters | $r_e=26\text{ mV}/I_E$; $r_o=V_A/I_{CQ}$; $h_{ie}=\beta r_e$; $h_{fe}=\beta$; $h_{oe}=1/r_o$ |
| Fixed / bypassed | $Z_i=R_B\parallel\beta r_e$; $Z_o=R_C\parallel r_o$; $A_v=-R_C/r_e$; $A_i=\beta$ |
| Unbypassed | $Z_b=\beta(r_e+R_E)$; $Z_i=R_B\parallel Z_b$; $Z_o=R_C$; $A_v=-\frac{R_C}{r_e+R_E}\approx-\frac{R_C}{R_E}$ |
| Follower | $Z_i=R_B\parallel Z_b$; $Z_o=R_E\parallel r_e\approx r_e$; $A_v=\frac{R_E}{R_E+r_e}\approx1$ |
| Collector feedback | $Z_i=R_{F1}\parallel\beta r_e$; $Z_o=R_C\parallel R_{F2}$; $A_v=-\frac{R_{F2}\parallel R_C}{r_e}$ |
| Hybrid fixed | $Z_i=R_B\parallel h_{ie}$; $Z_o=R_C$; $A_v=-\frac{h_{fe}R_C}{h_{ie}}$; $A_i=h_{fe}$ |

## $h$-model circuits (§18.10)
| | |
|---|---|
| Self/divider unbypassed | $Z_b=h_{ie}+(1+h_{fe})R_E$; $Z_i=R_B\parallel Z_b$; $A_v=-\frac{h_{fe}R_C}{Z_b}$ |
| Emitter follower | $Z_o=R_E\parallel\frac{h_{ie}}{h_{fe}}$; $A_v=\frac{R_E}{R_E+h_{ie}/h_{fe}}\approx1$ |
| Collector feedback | $Z_i=R_{F1}\parallel h_{ie}$; $Z_o=R_{F2}\parallel R_C\parallel\frac1{h_{oe}}$; $A_v\approx-\frac{h_{fe}(R_{F2}\parallel R_C)}{h_{ie}}$ |

## Hybrid-π (Ch. 19)
| | |
|---|---|
| Small-signal | $g_m=\frac{I_C}{V_T}$; $r_\pi=\frac{\beta}{g_m}$; $r_e=\frac{V_T}{I_E}$; $r_o=\frac{V_A}{I_C}$ |
| From $h$ | $r_{b'e}=\frac{h_{fe}}{g_m}$; $r_{bb'}=h_{ie}-r_{b'e}$; $r_{b'c}=\frac{r_{b'e}}{h_{re}}$; $r_{ce}=\frac1{h_{oe}-(1+h_{fe})g_{b'c}}$ |
| Capacitances | $C_e=\frac{g_m}{2\pi f_T}=\frac{W^2g_m}{2D_B}$; $C_c\propto V_{CB}^{-n}$ ($n=\frac12$ abrupt, $\frac13$ graded) |
| Frequencies | $f_\beta=\frac{1}{2\pi r_{b'e}(C_e+C_c)}$; $f_T=h_{fe}f_\beta$; valid to $\approx f_T/3$ |

## Stability (Ch. 20)
| | |
|---|---|
| General | $\Delta I_C=S\Delta I_{CO}+S'\Delta V_{BE}+S''\Delta\beta$; $S=\frac{\beta+1}{1-\beta\,\partial I_B/\partial I_C}$; $1\le S\le\beta+1$ |
| Fixed | $S=1+\beta$ |
| Emitter / divider | $S=\frac{\beta+1}{1+\beta R_E/(R_B+R_E)}$ (divider: $R_B\to R_{Th}$) |
| Collector feedback | $S=\frac{\beta+1}{1+\beta R_C/(R_B+R_C)}$ |
| Temperature | $I_{CO}$ doubles per 10 °C (+7 %/°C); $dV_{BE}/dT=-2.5$ mV/°C |
| Thermal | $P_D=\frac{T_j-T_A}{\theta_{jc}+\theta_{cs}+\theta_{sa}}$; stable if $\frac{\partial P_C}{\partial T_j}<\frac1\theta$; safe if $V_{CE}<\frac{V_{CC}}2$ |

## Darlington and mirror (Ch. 21)
| | |
|---|---|
| Darlington | $\beta_D=\beta_1\beta_2(+\beta_1+\beta_2)$; $V_{BE}\approx1.4$ V; $I_{B1}=\frac{V_{CC}-2V_{BE}}{R_B+\beta_DR_E}$ |
| Current mirror | $I_{REF}=\frac{V_{CC}-V_{BE}}{R}$; $I_O=\frac{I_{REF}}{1+2/\beta}$ |

## FETs (Ch. 22–25)
| | |
|---|---|
| JFET / D-MOSFET | $I_D=I_{DSS}(1-\frac{V_{GS}}{V_P})^2$; $V_{GS}=V_P(1-\sqrt{I_D/I_{DSS}})$; 4 points: $(0,I_{DSS}),(V_P,0),(\frac{V_P}2,\frac{I_{DSS}}4),(0.3V_P,\frac{I_{DSS}}2)$ |
| E-MOSFET | $I_D=k(V_{GS}-V_T)^2$; $k=\frac{I_{D(on)}}{(V_{GS(on)}-V_T)^2}$; $V_{DS(sat)}=V_{GS}-V_T$ |
| Parameters | $g_{m0}=\frac{2I_{DSS}}{\vert V_P\vert }$; $g_m=g_{m0}(1-\frac{V_{GS}}{V_P})=g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}$; E-MOS $g_m=2k(V_{GS}-V_T)$; $\mu=g_mr_d$ |
| Bias lines | fixed $V_{GS}=-V_{GG}$; self $V_{GS}=-I_DR_S$; divider $V_{GS}=V_G-I_DR_S$; E-MOS feedback $V_{GS}=V_{DS}=V_{DD}-I_DR_D$ |
| Output | $V_{DS}=V_{DD}-I_D(R_D+R_S)$ |
| CS amplifier | $Z_i=R_G$ (or $R_1\parallel R_2$); $Z_o=r_d\parallel R_D$; $A_v=-g_m(r_d\parallel R_D)$ |
| Unbypassed $R_S$ | $A_v=-\frac{g_mR_D}{1+g_mR_S+(R_D+R_S)/r_d}$ |
| Source follower / CG | $A_v=\frac{g_mR_S'}{1+g_mR_S'}$, $Z_o=R_S\parallel\frac1{g_m}$ / $A_v=g_mR_D$, $Z_i=R_S\parallel\frac1{g_m}$ |

## Frequency response (Ch. 26)
| | |
|---|---|
| Corner | $f=\frac{1}{2\pi RC}$; $\vert A_v\vert =0.707$ (−3 dB); dB $=20\log\vert A_v\vert $ |
| Low | $f_{L_S}=\frac{1}{2\pi(R_s+R_i)C_s}$; $f_{L_C}=\frac{1}{2\pi(R_L+R_o)C_C}$; $f_{L_E}=\frac{1}{2\pi R_eC_E}$, $R_e=R_E\parallel(\frac{R_s'}{\beta}+r_e)$; $f_L=\max$ |
| Miller | $C_{M_i}=(1-A_v)C_f$; $C_{M_o}=(1-\frac1{A_v})C_f$ |
| High | $C_i=C_{W_i}+C_{be}+C_{M_i}$; $C_o=C_{W_o}+C_{ce}+C_{M_o}$; $f_{H}=\min(\frac{1}{2\pi R_{Th_i}C_i},\frac{1}{2\pi R_{Th_o}C_o})$ |
| Gain–bandwidth | $f_\beta=\frac{1}{2\pi\beta r_e(C_{be}+C_{bc})}$; $f_T=\beta f_\beta$; $f_\beta=f_\alpha(1-\alpha)$ |
