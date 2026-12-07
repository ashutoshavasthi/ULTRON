# Chapter 20: Bias stability, thermal runaway and compensation

*Class notes EDC End Notes, pp. 1–6 and 24 · slides: Transistor Biasing, Compensation & Thermal Stability*

::: words
| Word / symbol | Plain meaning |
|---|---|
| Stabilisation | keeping the Q-point **fixed** even when temperature or the transistor changes |
| $I_{CO}$ ($I_{CBO}$) | **reverse saturation (leakage) current** of the collector–base junction; grows fast with temperature |
| Stability factor $S$ | how many times faster $I_C$ changes than $I_{CO}$: $S=\partial I_C/\partial I_{CO}$ |
| $S'$ | change of $I_C$ per volt change of $V_{BE}$: $\partial I_C/\partial V_{BE}$ (unit A/V) |
| $S''$ | change of $I_C$ per unit change of $\beta$: $\partial I_C/\partial\beta$ |
| Thermal runaway | heat → more $I_C$ → more heat → … until the transistor burns |
| Thermal resistance $\theta$ | temperature rise per watt of heat flowing, unit °C/W |
| $T_j$, $T_C$, $T_S$, $T_A$ | junction, case, heat-sink and ambient (air) temperature |
| $\theta_{jc},\theta_{cs},\theta_{sa}$ | junction-to-case, case-to-sink, sink-to-air thermal resistance |
| Heat sink | a metal finned block that carries heat away from a power transistor |
| Stabilisation vs compensation | **stabilisation** = negative-feedback resistors ($R_E$, $R_B$ to collector); **compensation** = temperature-sensitive parts (diode, thermistor, sensistor) that cancel the drift |
| Thermistor | resistor with a large **negative** temperature coefficient (NTC): resistance falls when hot |
| Sensistor | resistor with a **positive** temperature coefficient (PTC): resistance rises when hot |
:::

::: kid Why does a transistor "drift"?
A transistor is like a tap that opens a little more every time it gets warmer. Three things change with temperature: the **leak** $I_{CO}$ (doubles every 10 °C), the **turn-on voltage** $V_{BE}$ (falls 2.5 mV per °C) and the **gain** $\beta$ (rises). All three push $I_C$ **up**. More current means more heat, which opens the tap further. A good bias circuit pushes back: when $I_C$ rises, it automatically reduces $I_B$. The **stability factor** $S$ measures how well it pushes back: $S=1$ is perfect, $S=\beta+1$ is the worst.
:::

## 20.1 What changes with temperature (class p. 1)

Including leakage, the collector current is (Chapter 16)

$$I_C=\beta I_B+(\beta+1)I_{CO}.$$

| Quantity | How it changes | Rule |
|---|---|---|
| $I_{CO}$ | rises **7 % per °C**; **doubles every 10 °C** | $I_{CO}(T_2)=I_{CO}(T_1)\,2^{(T_2-T_1)/10}$ |
| $V_{BE}$ | falls about **2.5 mV per °C** | $\dfrac{dV_{BE}}{dT}\approx-2.5$ mV/°C |
| $\beta$ | rises with temperature (and differs from one transistor to the next) | |

Because $I_C=f(I_{CO},V_{BE},\beta)$, the total change is (chain rule, class p. 1)

$$\boxed{\Delta I_C=S\,\Delta I_{CO}+S'\,\Delta V_{BE}+S''\,\Delta\beta}$$

$$S=\frac{\partial I_C}{\partial I_{CO}}\Big|_{V_{BE},\beta},\qquad S'=\frac{\partial I_C}{\partial V_{BE}}\Big|_{I_{CO},\beta},\qquad S''=\frac{\partial I_C}{\partial\beta}\Big|_{I_{CO},V_{BE}}.$$

The slides call $S$ the **thermal stability factor** $S_{I_{CO}}$: "$I_C$ changes $S$ times as fast as $I_{CO}$". **The lower $S$, the better the stability.**

## 20.2 The general formula for $S$ (class p. 2)

Differentiate $I_C=\beta I_B+(\beta+1)I_{CO}$ with respect to $I_C$ ($\beta$ constant):

$$1=\beta\frac{\partial I_B}{\partial I_C}+(\beta+1)\frac{\partial I_{CO}}{\partial I_C}\ \Rightarrow\ (\beta+1)\frac{\partial I_{CO}}{\partial I_C}=1-\beta\frac{\partial I_B}{\partial I_C}$$

$$\boxed{S=\frac{\beta+1}{1-\beta\,\dfrac{\partial I_B}{\partial I_C}}}$$

To use it, write the base-loop KVL of the circuit, solve for $I_B$ and differentiate with respect to $I_C$. A good circuit makes $\partial I_B/\partial I_C$ **negative**: a rise in $I_C$ *reduces* $I_B$.

* **Maximum** $S=\beta+1$ when $\partial I_B/\partial I_C=0$ ($I_B$ does not react at all).
* **Minimum** $S=1$ when $\partial I_B/\partial I_C=-1$ (all of the extra $I_C$ is taken out of $I_B$).

::: flag Class p. 2: "Min S = (β+1)/(1−β)"
The page writes the minimum as $\dfrac{\beta+1}{1-\beta}$ with $\partial I_B/\partial I_C=+1$, then notices that it gives $S=-1$ for large $\beta$, "not possible because $S$ should be positive". The correct limit is $\partial I_B/\partial I_C=-1$, giving $S=\dfrac{\beta+1}{1+\beta}=1$. So **$1\le S\le\beta+1$**.
:::

## 20.3 $S$ for each bias circuit (class pp. 2–4)

{{fig p_stability_s|$S$ vs the resistor ratio for $\beta=100$: fixed bias stays at 101; emitter and divider bias fall towards 1 as $R_E/R_B$ (or $R_E/R_{Th}$) rises; collector feedback falls as $R_C/R_B$ rises.|74}}

### (1) Fixed bias

Base loop: $I_B=\dfrac{V_{CC}-V_{BE}}{R_B}$ does not contain $I_C$, so $\partial I_B/\partial I_C=0$ and

$$S=1+\beta\quad\text{(the worst possible).}$$

With $\beta=100$, a 1 µA rise of $I_{CO}$ moves $I_C$ by 101 µA. Slides: "a stability factor of less than 25 is preferred", so fixed bias is unsuitable for high-β transistors.

### (2) Self-bias (fixed bias with emitter resistor)

Base loop: $V_{CC}-I_BR_B-V_{BE}-(I_B+I_C)R_E=0$, so

$$I_B=\frac{V_{CC}-V_{BE}-I_CR_E}{R_B+R_E}\ \Rightarrow\ \frac{\partial I_B}{\partial I_C}=-\frac{R_E}{R_B+R_E}\ \Rightarrow\ \boxed{S=\frac{\beta+1}{1+\dfrac{\beta R_E}{R_B+R_E}}}$$

::: flag Class p. 3: first attempt "S = β+1"
The page first writes $I_B=\dfrac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}$, concludes $\partial I_B/\partial I_C=0$ and $S=\beta+1$, then redoes it properly. The first attempt is wrong because that $I_B$ formula already used $I_E=(\beta+1)I_B$, which hides the dependence on $I_C$. Keep $I_E=I_B+I_C$ as in the correct version above.
:::

### (3) Voltage-divider bias

Replace the divider by its Thevenin equivalent $R_{Th}=R_1\parallel R_2$, $V_{Th}=V_{CC}R_2/(R_1+R_2)$. The base loop is the same as self-bias with $R_B\to R_{Th}$:

$$I_B=\frac{V_{Th}-V_{BE}-I_CR_E}{R_{Th}+R_E}\ \Rightarrow\ \boxed{S=\frac{\beta+1}{1+\dfrac{\beta R_E}{R_{Th}+R_E}}}$$

If $R_{Th}/R_E\to0$, $S\to1$. Rule of thumb: keep $R_{Th}\le10R_E$ for $S\approx10$ or less.

### (4) Collector-to-base (dc feedback) bias

The resistor $R_C$ carries $I_C+I_B$: $V_{CC}-(I_C+I_B)R_C-I_BR_B-V_{BE}=0$, so

$$I_B=\frac{V_{CC}-V_{BE}-I_CR_C}{R_B+R_C}\ \Rightarrow\ \frac{\partial I_B}{\partial I_C}=-\frac{R_C}{R_B+R_C}\ \Rightarrow\ \boxed{S=\frac{\beta+1}{1+\dfrac{\beta R_C}{R_B+R_C}}}$$

::: flag Class p. 4: $\partial I_C/\partial I_B$ written for $\partial I_B/\partial I_C$
The boxed line reads "$\partial I_C/\partial I_B=-R_C/(R_B+R_C)$"; it is $\partial I_B/\partial I_C$. The final $S$ on the page is correct.
:::

### Merits and demerits (slides pp. 10–20)

| Circuit | $S$ | Merits | Demerits |
|---|---|---|---|
| Fixed bias | $1+\beta$ (very large) | simplest; Q moved easily by $R_B$ | unstable with temperature and $\beta$; prone to thermal runaway |
| Emitter resistor | $<1+\beta$ | stabilises against $T$ and $\beta$ | needs large $R_E$ (high $V_{CC}$) or small $R_B$; ac feedback reduces gain unless bypassed |
| Collector feedback | $<1+\beta$ | stabilises against $T$ and $\beta$; one supply | $R_F$ gives ac feedback (lower gain, lower $Z_i$); small collector swing if $R_F$ is small |
| Voltage divider | close to 1 possible | Q nearly independent of $\beta$; most widely used | extra resistors; low $R_1\parallel R_2$ wastes supply current and lowers $Z_i$ |

### $S'$ and $S''$ <span class="tag">extra</span>

For the divider (and self-bias with $R_{Th}\to R_B$), solving the base loop for $I_C$ gives $I_C=\beta\dfrac{V_{Th}-V_{BE}}{R_{Th}+(\beta+1)R_E}$ (neglecting $I_{CO}$), so

$$S'=\frac{\partial I_C}{\partial V_{BE}}=\frac{-\beta}{R_{Th}+(\beta+1)R_E},\qquad S''=\frac{\partial I_C}{\partial\beta}\approx\frac{I_C\,S}{\beta(1+\beta)}\quad\text{(Millman)}.$$

$S'$ is negative: $V_{BE}$ *falls* with temperature, so $\Delta I_C=S'\Delta V_{BE}$ is positive. For fixed bias $S'=-\beta/R_B$.

::: watch
@yt SEPCrdizWlU | 16. Stability Factor for Voltage Divider Biasing Method / Biasing Circuits in Hindi by Dinesh Arya | Tech Gurukul | Hindi | length not checked | Fast-track 28 of 35 · covers §20.1–20.4 stability factor S · then solve: Examples 20.1–20.3
:::


## 20.4 Worked problems from the class

::: ex Example 20.1: Divider bias: $S$, $I_C$, $V_{CE}$ (End Notes p. 5)
**Given:** $V_{CC}=22.5$ V, $R_1=90$ kΩ, $R_2=10$ kΩ, $R_C=5.6$ kΩ, $R_E=1$ kΩ, $\beta=55$, $V_{BE}=0.6$ V. **Find:** $S$, $I_C$, $V_{CE}$.

**Step 1 (Thevenin):** $R_{Th}=\dfrac{90\times10}{100}=9$ kΩ; $V_{Th}=22.5\times\dfrac{10}{100}=2.25$ V.
**Step 2 (S):** $S=\dfrac{56}{1+\dfrac{55\times1}{9+1}}=\dfrac{56}{6.5}=8.62$.
**Step 3 ($I_B$):** $I_B=\dfrac{2.25-0.6}{9+56\times1}=\dfrac{1.65}{65}=0.0254$ mA.
**Step 4 ($I_C$):** $I_C=55\times0.0254=1.40$ mA; $I_E=1.42$ mA.
**Step 5 ($V_{CE}$):** $V_{CE}=22.5-1.396\times5.6-1.422\times1=13.26$ V.

**Answer:** $S=8.62$, $I_C=1.40$ mA, $V_{CE}=13.3$ V (class: 8.61, 1.39 mA, 13.326 V; the small differences are rounding). **Meaning:** $S\approx9$ is well below 25, so this circuit is stable; a 10 µA rise in $I_{CO}$ moves $I_C$ by only 86 µA.
:::

::: ex Example 20.2: Collector-feedback bias: find $R_B$ and $S$ (End Notes p. 6, re-solved)
**Given:** $V_{CC}=9$ V, $R_C=0.5$ kΩ, $\beta=115$, $V_{BE}=0.7$ V, base current $I_B=0.08$ mA (see the flag). **Find:** $R_B$ and $S$.

{{fig c_collfb_problem|The class problem: 9 V, $R_C=0.5$ kΩ carrying $I_C+I_B$, $R_B$ from collector to base, $\beta=115$.|52}}

**Step 1:** $I_C=\beta I_B=115\times0.08=9.2$ mA.
**Step 2:** $V_C=9-(I_C+I_B)R_C=9-9.28\times0.5=4.36$ V.
**Step 3:** $R_B=\dfrac{V_C-V_{BE}}{I_B}=\dfrac{4.36-0.7}{0.08}=45.75$ kΩ.
**Step 4:** $S=\dfrac{116}{1+\dfrac{115\times0.5}{45.75+0.5}}=\dfrac{116}{2.243}=51.7$.

**Answer:** $R_B\approx45.8$ kΩ, $S\approx52$.
:::

::: flag End Notes p. 6: impossible numbers
The page uses $I_B=0.8$ mA, giving $I_C=92$ mA. That would drop $92\times0.5=46$ V across a 0.5 kΩ resistor on a 9 V supply, which is impossible (the transistor would saturate at $I_C\approx18$ mA). The page's own answers ($R_B=47.6$ kΩ, $S=52.85$) only make sense for $I_B\approx0.08$ mA, so "0.8 mA" is almost certainly a slip for **0.08 mA**. Re-solved above.
:::

::: ex Example 20.3: Zener-fixed base: find $\beta$ and $V_{CE}$ (End Notes pp. 6–7)
**Given:** $+10$ V; 4 kΩ from the supply to the base; a 6 V zener from base to ground; $R_C=200\ \Omega$; $R_E=530\ \Omega$; zener current 0.5 mA; $V_{BE}=0.7$ V. **Find:** $\beta$, $V_{CE}$.

{{fig c_zener_base|Zener-fixed base: the zener holds $V_B=6$ V, so $I_E$ is fixed by $R_E$ alone.|52}}

**Step 1 (current from the supply):** $I_{4k}=\dfrac{10-6}{4}=1$ mA.
**Step 2 (base current, KCL at the base):** $I_B=1-0.5=0.5$ mA.
**Step 3 (emitter, KVL):** $V_Z-V_{BE}-I_ER_E=0\Rightarrow I_E=\dfrac{6-0.7}{0.53}=10$ mA.
**Step 4:** $I_C=I_E-I_B=9.5$ mA; $\beta=\dfrac{9.5}{0.5}=19$.
**Step 5:** $V_{CE}=10-9.5\times0.2-10\times0.53=10-1.9-5.3=2.8$ V.

**Answer:** $\beta=19$, $V_{CE}=2.8$ V. **Meaning:** a zener holds the base voltage constant, so $I_E=(V_Z-V_{BE})/R_E$ does not depend on $\beta$ at all: very good stability.
:::

## 20.5 Thermal runaway and thermal stability (class p. 24)

The collector dissipates $P_C\approx V_{CE}I_C$. This heat raises $T_j$, which raises $I_{CO}$ and $I_C$, which raises $P_C$ again. If each round adds more heat than can escape, $T_j$ climbs until the transistor is destroyed: **thermal runaway**.

{{fig p_thermal_loop|The thermal-runaway loop: $T_j\uparrow\to I_{CO}\uparrow\to I_C\uparrow\to P_C\uparrow\to T_j\uparrow$. Bias stabilisation (small $S$) and a heat sink (small $\theta$) break it.|66}}

### Heat flow and thermal resistance

Heat flows from the junction through the case and the heat sink to the air, like current through series resistors (temperature plays the role of voltage):

$$P_D=\frac{T_j-T_A}{\theta_{jc}+\theta_{cs}+\theta_{sa}}=\frac{T_j-T_A}{\theta},\qquad\theta=\theta_{jc}+\theta_{cs}+\theta_{sa}\ (\text{°C/W}).$$

{{fig p_theta_ladder|Thermal "circuit": junction → case → sink → air. Each θ is a thermal resistance; the temperature drops across each like a voltage.|60}}

### Condition for thermal stability

The heat **generated** must rise more slowly with temperature than the heat **removed**:

$$\frac{\partial P_C}{\partial T_j}<\frac{\partial P_D}{\partial T_j}.$$

From $T_j-T_A=\theta P_D$, $\dfrac{\partial P_D}{\partial T_j}=\dfrac1\theta$, so

$$\boxed{\frac{\partial P_C}{\partial T_j}<\frac1\theta}$$

### The $V_{CE}<V_{CC}/2$ rule

For a circuit with total resistance $R=R_C+R_E$ in the collector–emitter loop, $P_C=I_C(V_{CC}-I_CR)$, so

$$\frac{\partial P_C}{\partial I_C}=V_{CC}-2I_CR.$$

If the Q-point satisfies $I_CR>V_{CC}/2$, i.e. $V_{CE}=V_{CC}-I_CR<V_{CC}/2$, then $\partial P_C/\partial I_C<0$: a rise in $I_C$ **reduces** the collector dissipation, and runaway cannot start. So:

$$\boxed{V_{CE}<\frac{V_{CC}}{2}\ \Rightarrow\ \text{self-protecting against thermal runaway}}$$

(class p. 24: "Prove: $V_{CE}<V_{CC}/2$").

::: ex Example 20.4: Heat-sink check <span class="tag">extra</span>
**Given:** $T_{j,\max}=150$ °C, $T_A=25$ °C, $\theta_{jc}=1.5$ °C/W, $\theta_{cs}=0.5$ °C/W, $\theta_{sa}=3$ °C/W. **Find:** the maximum safe dissipation.

**Step 1:** $\theta=1.5+0.5+3=5$ °C/W.
**Step 2:** $P_{D,\max}=\dfrac{150-25}{5}=25$ W.

**Answer:** 25 W. Without the heat sink ($\theta_{sa}$ of the bare case, say 40 °C/W) the same transistor could handle only $125/41.5\approx3$ W.
:::

::: watch
@yt WkQlKNfb6Sc | Lec-55 Introduction to Thermal Runaway of Transistor / A E / R K Classes / Hindi / | R K Classes | Hindi | length not checked | Fast-track 29 of 35 · covers §20.5 thermal runaway · then solve: Example 20.4
:::


## 20.6 Bias compensation (class p. 24; slides)

Stabilisation with $R_E$ costs gain. **Compensation** instead uses parts that drift in the *opposite* way, cancelling the drift of $V_{BE}$ or $I_{CO}$.

### (a) Diode compensation for $V_{BE}$: diode in the emitter

{{fig c_comp_diode_e|Diode in the emitter circuit, forward-biased by $V_{DD}$ through $R_D$. Its drop $V_D$ falls 2.5 mV/°C, exactly like $V_{BE}$, so the change cancels.|72}}

The base loop gives $I_E=\dfrac{V-V_{BE}+V_D}{R_E}$ (approximately). When the temperature rises, $V_{BE}$ and $V_D$ fall **together**, so $V_D-V_{BE}$ stays constant and $I_E$ (hence $I_C$) does not move. The diode must be the same material as the transistor.

### (b) Diode compensation for $I_{CO}$: diode in the $R_2$ position

{{fig c_comp_ico|A reverse-biased diode D in place of $R_2$. Its leakage $I_0$ grows with temperature at the same rate as $I_{CO}$.|62}}

The current through $R_1$ is $I\approx V_{CC}/R_1$ (constant). It splits into the diode leakage $I_0$ and the base current: $I_B=I-I_0$. Then $I_C=\beta I_B+(\beta+1)I_{CO}\approx\beta I+\beta(I_{CO}-I_0)$. If the diode and transistor are the same material, $I_0$ tracks $I_{CO}$ and $I_C\approx\beta I$, **independent of temperature**.

### (c) Thermistor and sensistor compensation

{{fig c_comp_thermistor|Thermistor $R_T$ (NTC) in place of $R_2$: when hot, $R_T$ falls, $V_B$ falls, and $I_C$ is pulled back down.|62}}

{{fig c_comp_sensistor|Sensistor $R_S$ (PTC) in place of $R_1$ (or parallel with $R_E$): when hot, $R_S$ rises, the base voltage falls, $I_C$ falls.|62}}

A **thermistor** has a negative temperature coefficient. Placed in the $R_2$ position (or in the emitter, in parallel with $R_E$ in some versions) it lowers $V_B$ (or raises the emitter drop) as $T$ rises, opposing the rise in $I_C$. A **sensistor** has a positive coefficient and is placed where a *rising* resistance lowers the forward bias, e.g. in the $R_1$ position.

::: remember Stabilisation vs compensation (exam favourite)
| | Stabilisation | Compensation |
|---|---|---|
| How | negative feedback with resistors ($R_E$, $R_B$ to collector, divider) | temperature-sensitive devices (diode, thermistor, sensistor) cancel the drift |
| Fights | all three ($I_{CO}$, $V_{BE}$, $\beta$) partly | the one quantity it is designed for |
| Cost | reduces ac gain (unless bypassed) | no gain loss; needs matched devices |
| Often | used together: divider + diode is common in power amplifiers |
:::

## 20.7 Practice

::: try Questions for Chapter 20
1. Define $S$, $S'$ and $S''$. Write $\Delta I_C$ in terms of them.
2. Derive $S=\dfrac{\beta+1}{1-\beta\,\partial I_B/\partial I_C}$ and give its maximum and minimum values.
3. Derive $S$ for (a) fixed bias, (b) collector-feedback bias.
4. Divider bias: $V_{CC}=12$ V, $R_1=40$ kΩ, $R_2=10$ kΩ, $R_C=2$ kΩ, $R_E=1$ kΩ, $\beta=100$, $V_{BE}=0.7$ V. Find $S$, $I_C$ and $V_{CE}$.
5. In Question 4, $I_{CO}$ is 20 nA at 25 °C. Estimate $I_{CO}$ at 75 °C and the resulting change in $I_C$.
6. A fixed-bias stage has $\beta=100$. By how much does $I_C$ change if $I_{CO}$ rises by 2 µA? Compare with Question 4.
7. Explain thermal runaway and derive the condition $\partial P_C/\partial T_j<1/\theta$.
8. Show that a transistor biased with $V_{CE}<V_{CC}/2$ cannot run away thermally.
9. Explain diode compensation for (a) $V_{BE}$ and (b) $I_{CO}$ with circuit diagrams.
10. Distinguish stabilisation and compensation.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

$S=\partial I_C/\partial I_{CO}$ ($V_{BE},\beta$ constant); $S'=\partial I_C/\partial V_{BE}$ ($I_{CO},\beta$ constant); $S''=\partial I_C/\partial\beta$ ($I_{CO},V_{BE}$ constant). $\Delta I_C=S\Delta I_{CO}+S'\Delta V_{BE}+S''\Delta\beta$.
</details>

<details markdown="1"><summary>Solution 2</summary>

See §20.2. Maximum $\beta+1$ ($\partial I_B/\partial I_C=0$), minimum 1 ($\partial I_B/\partial I_C=-1$).
</details>

<details markdown="1"><summary>Solution 3</summary>

(a) $I_B=(V_{CC}-V_{BE})/R_B$ has no $I_C$, so $\partial I_B/\partial I_C=0$, $S=1+\beta$.
(b) $V_{CC}-(I_C+I_B)R_C-I_BR_B-V_{BE}=0\Rightarrow I_B=\dfrac{V_{CC}-V_{BE}-I_CR_C}{R_B+R_C}$, $\partial I_B/\partial I_C=-\dfrac{R_C}{R_B+R_C}$, $S=\dfrac{\beta+1}{1+\beta R_C/(R_B+R_C)}$.
</details>

<details markdown="1"><summary>Solution 4</summary>

**Step 1:** $R_{Th}=\dfrac{40\times10}{50}=8$ kΩ; $V_{Th}=12\times\dfrac{10}{50}=2.4$ V.
**Step 2:** $S=\dfrac{101}{1+\dfrac{100\times1}{8+1}}=\dfrac{101}{12.11}=8.34$.
**Step 3:** $I_B=\dfrac{2.4-0.7}{8+101\times1}=\dfrac{1.7}{109}=0.0156$ mA; $I_C=1.56$ mA; $I_E=1.575$ mA.
**Step 4:** $V_{CE}=12-1.56\times2-1.575\times1=7.31$ V.

**Answer:** $S=8.34$, $I_C=1.56$ mA, $V_{CE}=7.3$ V.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** 50 °C rise = 5 doublings: $I_{CO}=20\times2^5=640$ nA.
**Step 2:** $\Delta I_{CO}=0.62$ µA; $\Delta I_C=S\Delta I_{CO}=8.34\times0.62=5.2$ µA.

**Answer:** $I_{CO}\approx0.64$ µA, $\Delta I_C\approx5\ \mu$A, only 0.3 % of 1.56 mA. (The $V_{BE}$ change, $-125$ mV, matters more: $S'=-100/109$ mA/V, $\Delta I_C=+0.11$ mA.)
</details>

<details markdown="1"><summary>Solution 6</summary>

$S=101$, $\Delta I_C=101\times2=202$ µA. With the divider of Question 4, $8.34\times2=16.7$ µA: twelve times better.
</details>

<details markdown="1"><summary>Solution 7</summary>

See §20.5. Runaway is the loop $T_j\uparrow\to I_{CO}\uparrow\to I_C\uparrow\to P_C\uparrow\to T_j\uparrow$. Stability needs $\partial P_C/\partial T_j<\partial P_D/\partial T_j$; with $T_j-T_A=\theta P_D$, $\partial P_D/\partial T_j=1/\theta$.
</details>

<details markdown="1"><summary>Solution 8</summary>

$P_C=I_C(V_{CC}-I_CR)$, $\partial P_C/\partial I_C=V_{CC}-2I_CR=2V_{CE}-V_{CC}$. If $V_{CE}<V_{CC}/2$ this is negative, so an increase in $I_C$ lowers $P_C$, and $\partial P_C/\partial T_j<0<1/\theta$ always holds.
</details>

<details markdown="1"><summary>Solution 9</summary>

See §20.6 (a) and (b) with their figures.
</details>

<details markdown="1"><summary>Solution 10</summary>

See the table at the end of §20.6.
</details>
:::
