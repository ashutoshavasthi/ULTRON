# Chapter 19: Small-signal and hybrid-π (Giacoletto) model

*Class notes EDC 19-10-26, pp. 7–8 · slides: BJT Small Signals Model, Hybrid-Pie-Model*

::: words
| Word / symbol | Plain meaning |
|---|---|
| Small signal | an ac signal so small ($v_{be}\ll V_T$, about ≤10 mV) that the transistor behaves linearly |
| Linearisation | replacing the curved $i_C$–$v_{BE}$ law by its **tangent** at the Q-point |
| $V_T$ | **thermal voltage** $kT/q\approx 25$–26 mV at room temperature |
| $g_m$ | **transconductance**: how many mA of collector current change per volt of base–emitter change, $g_m=I_C/V_T$ |
| $r_\pi$ | small-signal resistance between base and emitter, seen from the base, $r_\pi=\beta/g_m$ |
| $r_e$ | small-signal resistance seen from the emitter, $r_e=V_T/I_E=\alpha/g_m$ |
| $r_o$ | output resistance $V_A/I_C$ (Early effect) |
| VCCS / CCCS | voltage-controlled / current-controlled current source |
| Hybrid-π model | small-signal model shaped like the Greek letter π: $r_\pi$ on the left, source + $r_o$ on the right |
| T model | small-signal model shaped like a T, using $r_e$ |
| Giacoletto model | the **high-frequency** hybrid-π model with $r_{bb'}$, $r_{b'e}$, $r_{b'c}$, $r_{ce}$, $C_e$, $C_c$ |
| B′ | the **internal (virtual) base**, the active base region under the emitter |
| $r_{bb'}$ | **base-spreading resistance**: the ohmic resistance from the base lead to B′ |
| $r_{b'e}$ | resistance of the forward-biased emitter junction as seen from B′ |
| $r_{b'c}$ | **feedback** resistance from collector to B′ (Early effect / base-width modulation) |
| $r_{ce}$ | output resistance between collector and emitter |
| $C_e$ ($C_{b'e}$, $C_\pi$) | emitter-junction capacitance, mainly **diffusion** capacitance |
| $C_c$ ($C_{b'c}$, $C_\mu$) | collector-junction **transition** (depletion) capacitance |
| $g_{b'e},g_{b'c},g_{ce}$ | conductances $1/r_{b'e}$, $1/r_{b'c}$, $1/r_{ce}$ |
| $f_T$ | frequency at which the short-circuit CE current gain falls to **1** |
| $f_\beta$ | frequency at which $\vert h_{fe}\vert $ falls to $0.707\,h_{fe}$ (−3 dB) |
| $D_B$, $W$ | diffusion constant of minority carriers in the base; base width |
:::

::: kid A curve looks straight if you zoom in enough
The real transistor law is a steep exponential curve. But if the signal only wiggles the base voltage by a few millivolts, we are looking at a tiny piece of that curve, and a tiny piece of any smooth curve looks like a **straight line** (its tangent). A straight line means "current change = slope × voltage change", which is just a resistor and a controlled source. That slope is $g_m$. The hybrid-π model is that straight-line cartoon. At high frequencies the transistor also has two tiny built-in capacitors, so the full **Giacoletto** model adds them, plus a few extra resistors that describe the real silicon.
:::

## 19.1 Why a small-signal model: linearisation

*Slides: BJT Small Signals Model.* With the base–emitter voltage $v_{BE}=V_{BE}+v_{be}$ (dc + small ac),

$$i_C=I_Se^{v_{BE}/V_T}=I_Se^{V_{BE}/V_T}e^{v_{be}/V_T}=I_C\,e^{v_{be}/V_T}.$$

If $v_{be}\ll V_T$, the series $e^x\approx1+x$ gives

$$i_C\approx I_C\left(1+\frac{v_{be}}{V_T}\right)=I_C+\underbrace{\frac{I_C}{V_T}}_{g_m}v_{be}\quad\Rightarrow\quad i_c=g_mv_{be}.$$

This is the **small-signal approximation**: the signal current is proportional to the signal voltage, which works only while $v_{be}$ stays below about 10 mV. Graphically, $g_m$ is the **slope of the tangent** to the $i_C$–$v_{BE}$ curve at Q.

{{fig p_linearize|Linearisation: near the Q-point the exponential $i_C$–$v_{BE}$ curve is replaced by its tangent, whose slope is $g_m=I_C/V_T$. A small wiggle $v_{be}$ produces $i_c=g_mv_{be}$.|72}}

## 19.2 The four small-signal parameters

| Parameter | Formula | Comes from | Typical at $I_C=1$ mA, $\beta=100$ |
|---|---|---|---|
| Transconductance | $g_m=\dfrac{I_C}{V_T}$ | slope of $i_C$ vs $v_{BE}$ | 40 mA/V |
| Base input resistance | $r_\pi=\dfrac{v_{be}}{i_b}=\dfrac{\beta}{g_m}=\dfrac{V_T}{I_B}$ | $i_b=i_c/\beta=g_mv_{be}/\beta$ | 2.5 kΩ |
| Emitter resistance | $r_e=\dfrac{v_{be}}{i_e}=\dfrac{V_T}{I_E}=\dfrac{\alpha}{g_m}\approx\dfrac1{g_m}$ | $i_e=i_c/\alpha$ | 25 Ω |
| Output resistance | $r_o=\dfrac{V_A}{I_C}$ | Early effect | 100 kΩ ($V_A=100$ V) |

Useful links: $r_\pi=(\beta+1)r_e$ (so $r_\pi=\beta r_e=h_{ie}$ of Chapter 18), $g_mr_\pi=\beta$, and $g_mr_e=\alpha\approx1$.

::: trap Which current goes in $g_m$?
$g_m$ uses the **dc collector current** $I_C$ at the Q-point (not the signal current). Double $I_C$ and $g_m$ doubles while $r_\pi$ halves. Use 25 mV (Sedra) or 26 mV (Boylestad, class) consistently; answers differ by 4 %.
:::

## 19.3 Low-frequency hybrid-π and T models

Two equivalent ways to draw the same transistor:

{{fig c_pi_models|Low-frequency hybrid-π model. (a) VCCS form: $g_mv_\pi$. (b) CCCS form: $\beta i_b$. Both are identical, because $g_mv_\pi=g_m(i_br_\pi)=\beta i_b$. $r_o$ is added when the Early effect matters.|98}}

{{fig c_t_model|T model. (a) with $g_mv_\pi$; (b) with $\alpha i$. Here the emitter resistance $r_e$ sits in the emitter lead; convenient for CB amplifiers and circuits with an emitter resistor.|72}}

::: note When to use which
Use the **hybrid-π** model when the emitter is grounded (CE). Use the **T** model when there is a resistor in the emitter or the input is at the emitter (CB). They give identical answers. The $r_e$ model of Chapter 18 *is* the T model, and the $h$-model with $h_{re}=0$ *is* the hybrid-π model with $h_{ie}=r_\pi$, $h_{fe}=\beta$, $h_{oe}=1/r_o$.
:::

### The five-step procedure (slides)

1. Find the **dc operating point**, in particular $I_C$.
2. Compute the small-signal parameters $g_m=I_C/V_T$, $r_\pi=\beta/g_m$, $r_e=V_T/I_E$ (and $r_o$).
3. **Eliminate dc sources**: dc voltage sources → short circuits, dc current sources → open circuits.
4. Replace the BJT by one of its small-signal models.
5. Analyse the resulting circuit to find gain, input and output resistance.

::: ex Example 19.1: Sedra–Smith Ex. 7.5 (complete small-signal analysis)
**Given:** $V_{CC}=10$ V, $R_C=3$ kΩ, $V_{BB}=3$ V, $R_{BB}=100$ kΩ, $\beta=100$, $V_{BE}=0.7$ V, $V_T=25$ mV. **Find:** $A_v=v_o/v_i$.

{{fig c_sedra75|Left: the amplifier ($v_i$ in series with $V_{BB}$). Right: its small-signal equivalent; $V_{BB}$ and $V_{CC}$ are shorted and the BJT replaced by the hybrid-π model.|96}}

**Step 1 (dc):** $I_B=\dfrac{3-0.7}{100\text{ k}}=0.023$ mA; $I_C=\beta I_B=2.3$ mA; $V_C=10-2.3\times3=3.1$ V (active, since $V_C>V_B$).
**Step 2 (parameters):** $I_E=2.3/0.99=2.323$ mA, $r_e=25/2.323=10.8\ \Omega$; $g_m=2.3/25=92$ mA/V; $r_\pi=100/92=1.09$ kΩ.
**Step 3 (input divider):** $v_{be}=v_i\dfrac{r_\pi}{r_\pi+R_{BB}}=v_i\dfrac{1.09}{101.09}=0.0108\,v_i$ (Sedra rounds to $0.011v_i$).
**Step 4 (output):** $v_o=-g_mv_{be}R_C=-92\times3\times0.0108\,v_i$.
**Step 5:** $A_v=-2.97$ (Sedra prints $-3.04$ because of the rounding in Step 3).

**Answer:** $A_v\approx-3$. **Meaning:** the gain is small because almost all of $v_i$ is dropped across the large $R_{BB}$; only 1 % reaches the base. Also check the small-signal limit: for $v_{be}\le10$ mV, $v_i$ must stay below about $10/0.0108\approx0.93$ V peak.
:::

## 19.4 The high-frequency hybrid-π (Giacoletto) model

*Class notes 19-10-26, p. 7.* At high frequencies the junction capacitances can no longer be ignored, and the physical structure of the transistor matters. The class model (L. J. Giacoletto) is:

{{fig c_giacoletto|Giacoletto (high-frequency hybrid-π) model of a CE transistor. B′ is the internal base. The input is $r_{bb'}$ then $r_{b'e}\parallel C_e$; the feedback is $r_{b'c}\parallel C_c$; the output is $g_mV_{b'e}\parallel r_{ce}$.|96}}

| Element | What it physically is | Typical ($I_C=1.3$ mA, room temp.) |
|---|---|---|
| $r_{bb'}$ | ohmic resistance of the thin base layer between the base contact B and the active base B′ | 100 Ω |
| $r_{b'e}$ | forward-biased emitter junction seen from B′ | 1 kΩ |
| $r_{b'c}$ | feedback through base-width modulation (Early effect) | 4 MΩ |
| $r_{ce}$ | output resistance | 80 kΩ |
| $C_e$ | emitter diffusion + transition capacitance $C_{De}+C_{Te}\approx C_{De}$ | 100 pF |
| $C_c$ | collector-junction transition capacitance | 3 pF |
| $g_m$ | transconductance $I_C/V_T$ | 50 mA/V |

**Why it is called "hybrid-π":** the elements $r_{b'e}$, $r_{b'c}$ and $r_{ce}$ form the Greek letter π, and the parameters are a mixture (hybrid) of resistances, conductances and capacitances. The class also writes them as conductances: $g_{b'e}=1/r_{b'e}$, $g_{b'c}=1/r_{b'c}$, $g_{ce}=1/r_{ce}$.

::: remember Which elements matter
$r_{b'c}$ (MΩ) is so large it is normally **ignored**, and $r_{ce}$ is often ignored if the load is much smaller. $C_c$ is small but is **multiplied** by the amplifier gain (Miller effect, Chapter 26), so it dominates the high-frequency response.
:::

::: watch
@yt iTIQ93dogFE | Lec-80 Introduction to Hybrid-π Model of BJT with Parameters / A E  / R K Classes / Hindi / | R K Classes | Hindi | length not checked | Fast-track 27 of 35 · covers Ch 19 hybrid-π model · then solve: Examples 19.1, 19.2
:::


## 19.5 Getting the hybrid-π parameters from the $h$-parameters

*Class notes 19-10-26, p. 8.* The low-frequency $h$-parameters are measured, and the hybrid-π elements are calculated from them.

### (1) Transconductance $g_m$

The collector current is $I_C=\alpha I_E$ with $I_E\propto e^{V_{b'e}/V_T}$. Differentiating,

$$g_m=\frac{\partial I_C}{\partial V_{b'e}}=\frac{|I_C|}{V_T}.$$

(At $I_C=1.3$ mA: $g_m=1.3/26=50$ mA/V.)

### (2) Input resistance $r_{b'e}$

Short the output ($V_{ce}=0$). Since $r_{b'c}\gg r_{b'e}$, the whole base current $I_b$ flows through $r_{b'e}$: $V_{b'e}=I_br_{b'e}$. The short-circuit collector current is $I_c=g_mV_{b'e}=g_mr_{b'e}I_b$, so $h_{fe}=I_c/I_b=g_mr_{b'e}$:

$$r_{b'e}=\frac{h_{fe}}{g_m}=\frac{h_{fe}V_T}{|I_C|}.$$

### (3) Feedback resistance $r_{b'c}$

Open the input ($I_b=0$). Then $r_{b'e}$ and $r_{b'c}$ form a divider across $V_{ce}$: $h_{re}=\dfrac{V_{b'e}}{V_{ce}}=\dfrac{r_{b'e}}{r_{b'e}+r_{b'c}}$. Because $h_{re}\ll1$,

$$r_{b'c}\approx\frac{r_{b'e}}{h_{re}}.$$

### (4) Base-spreading resistance $r_{bb'}$

With the output shorted, the input sees $r_{bb'}$ in series with $r_{b'e}\parallel r_{b'c}\approx r_{b'e}$: $h_{ie}=r_{bb'}+r_{b'e}$, so

$$r_{bb'}=h_{ie}-r_{b'e}.$$

### (5) Output resistance $r_{ce}$

With the input open, the output current has three parts: through $r_{ce}$, through $r_{b'c}+r_{b'e}$, and the source $g_mV_{b'e}$ driven by the small fraction $h_{re}V_{ce}$. Adding them gives $h_{oe}=g_{ce}+(1+h_{fe})g_{b'c}$, so

$$r_{ce}=\frac1{h_{oe}-(1+h_{fe})g_{b'c}}\approx\frac1{h_{oe}-h_{fe}g_{b'c}}\quad\text{(class form)}.$$

### (6) The two capacitances

**Collector (transition) capacitance.** The reverse-biased collector junction is a parallel-plate capacitor with the depletion width $W$ as plate spacing: $C_c=\varepsilon A/W$. $W$ grows with reverse voltage, so

$$C_c\propto\frac1{V_{CB}^{\,n}},\qquad n=\tfrac12\ \text{(abrupt junction)},\ n=\tfrac13\ \text{(graded junction)}.$$

**Emitter (diffusion) capacitance.** Charge stored in the base: $C_e\approx C_{De}=g_m\dfrac{W^2}{2D_B}$ ($W$ = base width). It is proportional to $I_E$ (through $g_m$). The short-circuit current gain falls to 1 at $f_T\approx\dfrac{g_m}{2\pi(C_e+C_c)}$, so, neglecting $C_c$,

$$C_e=\frac{g_m}{2\pi f_T}.$$

::: formula All conversion formulas on one card (class p. 8)
$g_m=\dfrac{|I_C|}{V_T}$ · $r_{b'e}=\dfrac{h_{fe}}{g_m}$ · $r_{b'c}=\dfrac{r_{b'e}}{h_{re}}$ · $r_{bb'}=h_{ie}-r_{b'e}$ · $r_{ce}=\dfrac1{h_{oe}-(1+h_{fe})g_{b'c}}$ · $C_c=\dfrac{\varepsilon A}{W}\propto V_{CB}^{-n}$ · $C_e=\dfrac{W^2g_m}{2D_B}=\dfrac{g_m}{2\pi f_T}$
:::

::: ex Example 19.2: Hybrid-π parameters from $h$-parameters (Millman's standard transistor)
**Given:** $I_C=1.3$ mA, $V_T=26$ mV, $h_{ie}=1.1$ kΩ, $h_{re}=2.5\times10^{-4}$, $h_{fe}=50$, $h_{oe}=25\ \mu$A/V, $f_T=80$ MHz. **Find:** all hybrid-π elements.

**Step 1:** $g_m=1.3/26=0.05$ A/V $=50$ mA/V.
**Step 2:** $r_{b'e}=50/0.05=1000\ \Omega$.
**Step 3:** $r_{b'c}=1000/(2.5\times10^{-4})=4$ MΩ, so $g_{b'c}=0.25\ \mu$S.
**Step 4:** $r_{bb'}=1100-1000=100\ \Omega$.
**Step 5:** $r_{ce}=\dfrac1{25\times10^{-6}-51\times0.25\times10^{-6}}=\dfrac1{12.25\ \mu}=81.6$ kΩ (class form with 50: exactly 80 kΩ).
**Step 6:** $C_e=\dfrac{0.05}{2\pi\times80\times10^6}=99.5$ pF ≈ 100 pF.

**Answer:** $g_m=50$ mA/V, $r_{bb'}=100\ \Omega$, $r_{b'e}=1$ kΩ, $r_{b'c}=4$ MΩ, $r_{ce}\approx80$ kΩ, $C_e\approx100$ pF: exactly the "typical values" table above. **Meaning:** $r_{bb'}$ is small, $r_{b'c}$ is huge, and $C_e$ is about 30 times $C_c$.
:::

## 19.6 Gain versus frequency, $f_\beta$ and $f_T$

With the output shorted, $C_e$ and $C_c$ are in parallel across $r_{b'e}$. As frequency rises their reactance shunts $r_{b'e}$, $V_{b'e}$ falls and so does the current gain:

$$h_{fe}(f)=\frac{h_{fe}}{1+jf/f_\beta},\qquad f_\beta=\frac{g_{b'e}}{2\pi(C_e+C_c)}=\frac{1}{2\pi r_{b'e}(C_e+C_c)},\qquad f_T\approx h_{fe}f_\beta=\frac{g_m}{2\pi(C_e+C_c)}.$$

{{fig p_hfe_freq|Short-circuit CE current gain vs frequency (log–log): flat at $h_{fe}$, −3 dB at $f_\beta$, then falls 20 dB/decade and reaches 1 (0 dB) at $f_T=h_{fe}f_\beta$.|72}}

For Example 19.2: $f_\beta=\dfrac1{2\pi\times1000\times103\text{ pF}}=1.55$ MHz and $f_T=50\times1.55=77$ MHz (≈ the 80 MHz given). $f_T$ is also called the **gain–bandwidth product**.

### Validity of the hybrid-π model (slides pp. 23–25)

The model's elements are frequency-independent only while the diffusion time across the base is short compared with the signal period: $2\pi f\dfrac{W^2}{6D_B}\ll1$. Using $\dfrac{W^2}{2D_B}=\dfrac{C_e}{g_m}=\dfrac1{2\pi f_T}$ gives $\dfrac{W^2}{6D_B}=\dfrac1{6\pi f_T}$, so the condition becomes $f\ll3f_T$. In practice the model is accepted **up to about $f_T/3$**.

::: flag Slide p. 25: "≪ 3 fT" and "fT/3"
The algebra on the slide ends with $f\ll3f_T$, then the text says "valid up to approximately $f_T/3$". Both appear in textbooks; "≪" means "at least several times smaller", which is why the safe working rule is $f_T/3$. Use $f_T/3$ in exams.
:::

## 19.7 How the parameters vary (slides p. 27)

| Parameter | as $\vert I_C\vert $ increases | as $\vert V_{CE}\vert $ increases | as $T$ increases |
|---|---|---|---|
| $g_m$ | increases | independent | decreases |
| $r_{b'e}$ | decreases | increases | increases |
| $r_{b'c}$ | decreases | increases | increases |
| $r_{bb'}$ | decreases | independent | increases |
| $C_e$ | increases | decreases | decreases |
| $C_c$ | independent | decreases | independent |
| $h_{ie}$ | decreases | increases | increases |
| $h_{fe}$ | increases at small $I_C$, decreases at large $I_C$ | increases | increases |

*How to remember:* $g_m=I_C/V_T$ rises with $I_C$ and falls with $T$ ($V_T\propto T$); $r_{b'e}=h_{fe}/g_m$ does the opposite; $C_c$ depends only on the reverse voltage; $C_e\propto g_m$ follows $I_C$.

::: flag Slides p. 11 vs p. 27: $C_e$ and temperature
p. 11 says $C_{De}$ "is independent of temperature" while the table on p. 27 says $C_e$ "decreases" with $T$. Since $C_e=g_mW^2/2D_B$ and $g_m\propto1/T$ (with $D_B$ only weakly temperature-dependent), a small decrease is the better answer; in theory questions write "nearly independent, decreases slightly".
:::

## 19.8 Practice

::: try Questions for Chapter 19
1. A BJT has $I_C=2$ mA, $\beta=120$, $V_A=100$ V. Find $g_m$, $r_\pi$, $r_e$ and $r_o$ ($V_T=26$ mV).
2. $h_{ie}=2$ kΩ, $h_{re}=10^{-4}$, $h_{fe}=100$, $h_{oe}=20\ \mu$A/V at $I_C=2$ mA. Find all low-frequency hybrid-π resistances and $g_m$.
3. A transistor has $h_{fe}=100$ and $f_\beta=2$ MHz at $I_C=2$ mA. Find $f_T$ and $C_e$ (neglect $C_c$).
4. $C_c=3$ pF at $V_{CB}=5$ V. Find $C_c$ at $V_{CB}=20$ V for (a) an abrupt junction, (b) a graded junction.
5. Repeat Example 19.1 with $V_{BB}=1.7$ V (all else the same). Find $I_C$, $g_m$, $r_\pi$ and $A_v$.
6. Draw the Giacoletto model and state the physical meaning of each element. Why is $r_{b'c}$ usually ignored?
7. Derive $r_{b'e}=h_{fe}/g_m$ and $r_{bb'}=h_{ie}-r_{b'e}$.
8. Up to what frequency is the hybrid-π model valid? Give the reasoning.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

**Step 1:** $g_m=2/26=76.9$ mA/V.
**Step 2:** $r_\pi=120/76.9\text{ m}=1.56$ kΩ.
**Step 3:** $I_E=2\times121/120=2.017$ mA; $r_e=26/2.017=12.9\ \Omega$.
**Step 4:** $r_o=100/2\text{ m}=50$ kΩ.

**Answer:** 76.9 mA/V, 1.56 kΩ, 12.9 Ω, 50 kΩ.
</details>

<details markdown="1"><summary>Solution 2</summary>

**Step 1:** $g_m=2/26=76.9$ mA/V.
**Step 2:** $r_{b'e}=100/0.0769=1.3$ kΩ.
**Step 3:** $r_{bb'}=2000-1300=700\ \Omega$.
**Step 4:** $r_{b'c}=1300/10^{-4}=13$ MΩ, $g_{b'c}=0.077\ \mu$S.
**Step 5:** $r_{ce}=\dfrac1{20\ \mu-101\times0.077\ \mu}=\dfrac1{12.2\ \mu}=81.8$ kΩ (class form with 100: 81.3 kΩ).

**Answer:** $g_m=76.9$ mA/V, $r_{b'e}=1.3$ kΩ, $r_{bb'}=700\ \Omega$, $r_{b'c}=13$ MΩ, $r_{ce}\approx82$ kΩ.
</details>

<details markdown="1"><summary>Solution 3</summary>

**Step 1:** $f_T=h_{fe}f_\beta=100\times2=200$ MHz.
**Step 2:** $g_m=2/26=76.9$ mA/V.
**Step 3:** $C_e=\dfrac{0.0769}{2\pi\times200\times10^6}=61$ pF.

**Answer:** $f_T=200$ MHz, $C_e\approx61$ pF.
</details>

<details markdown="1"><summary>Solution 4</summary>

$C_c\propto V_{CB}^{-n}$, so $C_{c2}=C_{c1}(V_1/V_2)^n=3\times(5/20)^n$.
(a) $n=\tfrac12$: $3\times0.5=1.5$ pF. (b) $n=\tfrac13$: $3\times0.63=1.89$ pF.

**Answer:** 1.5 pF (abrupt), 1.89 pF (graded). Raising the reverse bias widens the depletion layer and lowers $C_c$.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** $I_B=(1.7-0.7)/100\text{ k}=0.01$ mA; $I_C=1$ mA; $V_C=10-3=7$ V (active).
**Step 2:** $g_m=1/25=40$ mA/V; $r_\pi=100/40=2.5$ kΩ.
**Step 3:** $v_{be}/v_i=2.5/102.5=0.0244$.
**Step 4:** $A_v=-40\times3\times0.0244=-2.93$.

**Answer:** $I_C=1$ mA, $g_m=40$ mA/V, $r_\pi=2.5$ kΩ, $A_v\approx-2.9$. Halving $I_C$ halved $g_m$ but doubled $r_\pi$, so more of $v_i$ reaches the base and the gain hardly changes.
</details>

<details markdown="1"><summary>Solution 6</summary>

See the figure and table of §19.4. $r_{bb'}$ = base-spreading resistance; $r_{b'e}$ = emitter-junction resistance seen from B′; $r_{b'c}$ = collector–base feedback (Early effect); $r_{ce}$ = output resistance; $C_e$ = emitter diffusion capacitance; $C_c$ = collector transition capacitance; $g_mV_{b'e}$ = the transistor action. $r_{b'c}$ (MΩ) is in parallel with the much smaller $r_{b'e}$ (kΩ) and the circuit around it, so it carries negligible current.
</details>

<details markdown="1"><summary>Solution 7</summary>

See §19.5 (2) and (4): with the output shorted, $V_{b'e}=I_br_{b'e}$ and $I_c=g_mV_{b'e}$, so $h_{fe}=g_mr_{b'e}$. The input then sees $r_{bb'}+r_{b'e}\parallel r_{b'c}\approx r_{bb'}+r_{b'e}=h_{ie}$.
</details>

<details markdown="1"><summary>Solution 8</summary>

See §19.6: the elements stay frequency-independent while $2\pi fW^2/6D_B\ll1$, i.e. $f\ll3f_T$; the accepted working limit is $f\approx f_T/3$.
</details>
:::
