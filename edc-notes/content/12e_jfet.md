# Chapter 22: The field-effect transistor and the JFET

*Class notes EDC End Notes, pp. 9–10, 15 · slides: FET Construction and Analysis (pp. 1–28)*

::: words
| Word / symbol | Plain meaning |
|---|---|
| FET | **field-effect transistor**: the current is controlled by an **electric field** set up by a gate **voltage** |
| Unipolar | current carried by **one** type of carrier only (electrons in n-channel, holes in p-channel) |
| JFET | **junction** FET: the gate is a reverse-biased pn junction |
| MOSFET | metal-oxide-semiconductor FET: the gate is insulated by a thin SiO₂ layer (Chapter 24) |
| Source (S) | terminal where the majority carriers **enter** the channel |
| Drain (D) | terminal where they **leave** ("drain out") |
| Gate (G) | the two heavily doped p regions (connected together) that squeeze the channel |
| Channel | the n-type path between the gates through which current flows from source to drain |
| Depletion region | region near the junction with no free carriers; it acts as an insulator |
| $I_{DSS}$ | **drain-to-source current with gate shorted** ($V_{GS}=0$): the **maximum** drain current |
| $V_P$ | **pinch-off voltage**: the $V_{GS}$ that cuts the current to zero ($V_{GS(\text{off})}$); negative for n-channel |
| Pinch-off | the two depletion regions touch, so $I_D$ stops rising and stays constant |
| Ohmic region | small $V_{DS}$: the JFET acts as a voltage-controlled **resistor** |
| Saturation (active) region | $V_{DS}$ above pinch-off: $I_D$ is constant and set by $V_{GS}$ only (used for amplifiers) |
| Shockley's equation | $I_D=I_{DSS}(1-V_{GS}/V_P)^2$ |
| $r_d$, $g_m$, $\mu$ | ac drain resistance, transconductance, amplification factor |
:::

::: kid A garden hose you squeeze
A JFET is a hose (the n-channel) with water (electrons) flowing from the tap (source) to the outlet (drain). The gate is your hand around the hose. Squeezing harder (more negative $V_{GS}$) makes the hose narrower and less water flows. Squeeze enough and the hose is closed: that gate voltage is the **pinch-off voltage** $V_P$. Your hand does not add any water to the hose, so the gate takes almost **no current**. That is why a FET is **voltage**-controlled, while a BJT is **current**-controlled.
:::

## 22.1 Why FETs? (class p. 9)

The class lists the reasons to use a FET:

* **Fast switching**: no minority-carrier storage, so it turns off quickly (MOSFETs especially).
* **Cost**: very small and cheap to make in integrated circuits (millions of MOSFETs on one chip).
* **Unipolar**: only majority carriers carry current.
* **Voltage controlled**: the gate draws practically no current, so the **input resistance is very high** (10⁸–10¹⁵ Ω).
* **Noise immunity**: less noise than a BJT (no junction crossing by the signal current).
* **Thermal stability**: $I_D$ *falls* as temperature rises (mobility drops), so there is **no thermal runaway**.

### Family tree

FET → **JFET** (n-channel, p-channel) and **MOSFET** (insulated gate, SiO₂; high-power applications) → MOSFET → **depletion** type and **enhancement** type.

### BJT vs FET <span class="tag">extra</span>

| | BJT | FET |
|---|---|---|
| Control | current ($I_B$) | voltage ($V_{GS}$) |
| Carriers | bipolar (electrons and holes) | unipolar |
| Input resistance | low–medium (kΩ) | very high (MΩ–TΩ) |
| Gain | high voltage gain ($g_m\approx40$ mA/V at 1 mA) | lower ($g_m$ a few mA/V) |
| Thermal | thermal runaway possible | $I_D$ falls with $T$: stable |
| Noise | more | less |
| Size | larger | smaller; ideal for ICs |
| Law | $I_C=\beta I_B$ (linear) | $I_D=I_{DSS}(1-V_{GS}/V_P)^2$ (square law) |

## 22.2 Construction of the n-channel JFET (class p. 9)

A bar of n-type silicon has ohmic contacts at both ends: the **drain** (top) and **source** (bottom). Two heavily doped p⁺ regions are diffused into the sides and joined together to form the **gate**. The n-region between them is the **channel**. In a p-channel JFET all doping types are swapped and all voltages and currents reverse.

**Symbol:** the arrow on the gate points **into** the channel for n-channel (p gate → n channel, like a diode arrow) and **out** for p-channel.

## 22.3 Operation (slides pp. 7–12)

The gate–channel junction is **always reverse-biased** ($V_{GS}\le0$ for n-channel), so $I_G\approx0$.

{{fig p_jfet_operation|n-channel JFET operation. (a) $V_{GS}=0$, small $V_{DS}$: thin depletion regions, the channel is wide open. (b) $V_{GS}<0$: the depletion regions widen and the channel narrows. (c) $V_{DS}$ raised to $V_P$: the depletion regions are wider near the drain (more reverse bias there) and touch: pinch-off.|98}}

1. **$V_{GS}=0$, $V_{DS}=0$:** no current; thin, uniform depletion regions.
2. **$V_{GS}<0$, $V_{DS}=0$:** the reverse bias widens the depletion regions; the channel narrows (higher resistance).
3. **$V_{GS}=0$, $V_{DS}$ increasing:** at first the channel acts as a resistor $R=\rho L/A$, so $I_D=V_{DS}/R$ rises linearly (**ohmic region**). The drain end is more reverse-biased than the source end, so the depletion regions become wedge-shaped. When $V_{DS}=|V_P|$ they **touch** near the drain: **pinch-off**. Beyond this, $I_D$ stays at $I_{DSS}$ (**saturation**). (It does not fall to zero: the narrow, high-field pinched region still lets carriers through.)
4. **$V_{GS}$ negative and $V_{DS}$ increasing:** pinch-off occurs at a lower $V_{DS}=V_{GS}-V_P$, and the saturation current is smaller. When $V_{GS}=V_P$ the channel is closed for any $V_{DS}$: $I_D=0$ (**cut-off**).

At very large $V_{DS}$ the gate–drain junction breaks down and $I_D$ rises sharply (**breakdown region**: avoid).

::: watch
@yt TEtq3PLRXAA | Lec-64  Construction and Working of JFET & Output Characteristics / EDC / R K Classes / Hindi / | R K Classes | Hindi | length not checked | video 31 of 43, for §22.3 Operation (slides pp. 7–12)
:::

## 22.4 Characteristics and Shockley's equation (class p. 10)

{{fig p_jfet_char|Characteristics of an n-JFET with $I_{DSS}=12$ mA, $V_P=-5$ V. Left: transfer curve $I_D$ vs $V_{GS}$. Right: drain curves for $V_{GS}=0$ to $-4$ V, with the ohmic region, the pinch-off locus and the saturation region.|100}}

In the saturation region the drain current depends only on $V_{GS}$:

$$\boxed{I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2}\qquad\text{(Shockley's equation)}$$

Solving for $V_{GS}$ (class p. 10):

$$\left(1-\frac{V_{GS}}{V_P}\right)=\sqrt{\frac{I_D}{I_{DSS}}}\ \Rightarrow\ \boxed{V_{GS}=V_P\left(1-\sqrt{\frac{I_D}{I_{DSS}}}\right)}$$

The class definition: **$I_{DSS}$** is the "shorted-gate drain current" ($V_{GS}=0$), the **maximum** drain current; **$V_P$** is the voltage at which the current "starts becoming constant" on the drain curve for $V_{GS}=0$, and equals the $V_{GS}$ that cuts the current off.

### Sketching the transfer curve with four points (class p. 10)

{{fig p_shockley4|The four-point method for $I_{DSS}=8$ mA, $V_P=-6$ V: ① (0, $I_{DSS}$), ② ($V_P$, 0), ③ ($V_P/2$, $I_{DSS}/4$), ④ ($0.3V_P$, $I_{DSS}/2$).|66}}

| Point | $V_{GS}$ | $I_D$ | Check with Shockley |
|---|---|---|---|
| ① | 0 | $I_{DSS}$ | $(1-0)^2=1$ |
| ② | $V_P$ | 0 | $(1-1)^2=0$ |
| ③ | $V_P/2$ | $I_{DSS}/4$ | $(1-0.5)^2=0.25$ |
| ④ | $0.3V_P$ | $I_{DSS}/2$ | $(1-0.3)^2=0.49\approx0.5$ |

Join the four points with a smooth curve: this is all you need for graphical bias analysis (Chapter 23).

::: ex Example 22.1: Transfer table (slides, $I_{DSS}=12$ mA, $V_P=-5$ V)
**Find:** $I_D$ for $V_{GS}=0,-1,-2,-3,-4,-5$ V.

**Formula:** $I_D=12(1-V_{GS}/(-5))^2=12(1+V_{GS}/5)^2$.

| $V_{GS}$ (V) | 0 | −1 | −2 | −3 | −4 | −5 |
|---|---|---|---|---|---|---|
| $1+V_{GS}/5$ | 1 | 0.8 | 0.6 | 0.4 | 0.2 | 0 |
| $I_D$ (mA) | 12 | 7.68 | 4.32 | 1.92 | 0.48 | 0 |

**Meaning:** equal steps of $V_{GS}$ do **not** give equal steps of $I_D$; the square law makes the curve bend.
:::

::: ex Example 22.2: Gate voltage for a given current
**Given:** $I_{DSS}=10$ mA, $V_P=-8$ V. **Find:** $V_{GS}$ for $I_D=4$ mA.

**Step 1:** $\sqrt{4/10}=0.632$.
**Step 2:** $V_{GS}=-8(1-0.632)=-2.94$ V.

**Answer:** $V_{GS}=-2.94$ V.
:::

::: trap Signs of $V_P$ and $V_{GS}$
For an **n-channel** JFET $V_P$ is **negative** and $V_{GS}$ ranges from $V_P$ to 0; $V_{GS}/V_P$ is then positive and between 0 and 1. For a p-channel JFET both are positive. Never use $V_{GS}>0$ on an n-JFET: the gate junction would be forward-biased and draw current.
:::

::: watch
@yt 8cZBBh6f4lw | Transfer characteristics of jfet in hindi and english / n channel jfet transfer curve  graph part -4 | vks physics academy | Hindi | length not checked | video 32 of 43, for §22.4 Characteristics and Shockley's equation (class p. 10)
:::

## 22.5 JFET parameters (class p. 15)

| Parameter | Definition | Meaning / typical |
|---|---|---|
| **AC drain resistance** $r_d$ | $r_d=\dfrac{\Delta V_{DS}}{\Delta I_D}\Big\vert _{V_{GS}\text{ const}}$ | inverse slope of a drain curve in saturation; 10–100 kΩ ("dynamic drain resistance") |
| **Transconductance** $g_m$ | $g_m=\dfrac{\Delta I_D}{\Delta V_{GS}}\Big\vert _{V_{DS}\text{ const}}$ | slope of the transfer curve; siemens (S, mho); also $g_{fs}$, $y_{fs}$; 1–10 mS |
| **Amplification factor** $\mu$ | $\mu=\dfrac{\Delta V_{DS}}{\Delta V_{GS}}\Big\vert _{I_D\text{ const}}$ | dimensionless; $\mu=g_mr_d$ |
| **DC drain resistance** $R_{DS}$ | $R_{DS}=\dfrac{V_{DS}}{I_D}$ | static (ohmic) resistance |
| **Power dissipation** $P_D$ | $P_D=V_{DS}I_D$ | must stay below the rating |

### $g_m$ from Shockley's equation (class p. 15)

$$g_m=\frac{dI_D}{dV_{GS}}=2I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)\left(-\frac1{V_P}\right)=\frac{-2I_{DSS}}{V_P}\left(1-\frac{V_{GS}}{V_P}\right)$$

At $V_{GS}=0$ this is the maximum, $g_{m0}=\dfrac{2I_{DSS}}{|V_P|}$, so

$$\boxed{g_m=g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)=g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}}$$

**Why $\mu=g_mr_d$:** $\mu=\dfrac{\Delta V_{DS}}{\Delta V_{GS}}=\dfrac{\Delta V_{DS}}{\Delta I_D}\cdot\dfrac{\Delta I_D}{\Delta V_{GS}}=r_d\,g_m$.

::: flag Slides p. 27: "unit of µ is Siemens"
The slide for the amplification factor repeats the $g_m$ text ("unit Siemens… forward transconductance"). $\mu$ is a ratio of two voltages, so it has **no unit**.
:::

::: ex Example 22.3: JFET parameters
**Given:** $I_{DSS}=12$ mA, $V_P=-5$ V, $r_d=50$ kΩ, Q-point $V_{GS}=-2$ V, $V_{DS}=10$ V. **Find:** $g_{m0}$, $g_m$, $\mu$, $I_D$, $R_{DS}$, $P_D$.

**Step 1:** $g_{m0}=\dfrac{2\times12}{5}=4.8$ mS.
**Step 2:** $g_m=4.8(1-\tfrac{-2}{-5})=4.8\times0.6=2.88$ mS.
**Step 3:** $\mu=g_mr_d=2.88\text{ m}\times50\text{ k}=144$.
**Step 4:** $I_D=12(0.6)^2=4.32$ mA.
**Step 5:** $R_{DS}=10/4.32\text{ m}=2.31$ kΩ; $P_D=10\times4.32=43.2$ mW.

**Answer:** $g_{m0}=4.8$ mS, $g_m=2.88$ mS, $\mu=144$, $I_D=4.32$ mA, $R_{DS}=2.31$ kΩ, $P_D=43.2$ mW. (Check: $g_{m0}\sqrt{I_D/I_{DSS}}=4.8\sqrt{0.36}=2.88$ mS.)
:::

## 22.6 Practice

::: try Questions for Chapter 22
1. List six advantages of a FET over a BJT.
2. Explain the operation of an n-channel JFET for (a) $V_{GS}<0$, $V_{DS}=0$; (b) $V_{GS}=0$, $V_{DS}$ increasing. Define pinch-off.
3. Sketch the drain and transfer characteristics and mark the ohmic, saturation, breakdown and cut-off regions.
4. $I_{DSS}=8$ mA, $V_P=-4$ V. Find $I_D$ at $V_{GS}=-1$ V and $V_{GS}$ for $I_D=2$ mA.
5. Plot the transfer curve for $I_{DSS}=6$ mA, $V_P=-3$ V by the four-point method.
6. Derive $g_m=g_{m0}(1-V_{GS}/V_P)$ and show that $\mu=g_mr_d$.
7. $I_{DSS}=10$ mA, $V_P=-5$ V. Find $g_m$ at $I_D=2.5$ mA.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

See §22.1: voltage controlled (very high input resistance), unipolar, less noise, thermally stable (no runaway), fast switching, small and cheap in ICs.
</details>

<details markdown="1"><summary>Solution 2</summary>

See §22.3 (cases 2 and 3). Pinch-off: the two depletion regions meet near the drain; beyond it $I_D$ is constant.
</details>

<details markdown="1"><summary>Solution 3</summary>

See the figure in §22.4: ohmic region left of the pinch-off locus $V_{DS}=V_{GS}-V_P$; saturation to the right; breakdown at very large $V_{DS}$; cut-off for $V_{GS}\le V_P$.
</details>

<details markdown="1"><summary>Solution 4</summary>

**Step 1:** $I_D=8(1-\tfrac{-1}{-4})^2=8(0.75)^2=4.5$ mA.
**Step 2:** $V_{GS}=-4(1-\sqrt{2/8})=-4(1-0.5)=-2$ V.

**Answer:** 4.5 mA; −2 V.
</details>

<details markdown="1"><summary>Solution 5</summary>

① (0 V, 6 mA); ② (−3 V, 0); ③ (−1.5 V, 1.5 mA); ④ (−0.9 V, 3 mA). Join smoothly.
</details>

<details markdown="1"><summary>Solution 6</summary>

See §22.5.
</details>

<details markdown="1"><summary>Solution 7</summary>

**Step 1:** $g_{m0}=2\times10/5=4$ mS.
**Step 2:** $g_m=4\sqrt{2.5/10}=4\times0.5=2$ mS.

**Answer:** 2 mS.
</details>
:::
