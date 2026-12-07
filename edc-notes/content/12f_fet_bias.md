# Chapter 23: JFET dc biasing

*Class notes EDC End Notes, pp. 11–14 · slides: FET DC Biasing (pp. 1–26), FET Biasing (Boylestad pages, pptx) · common-gate: FET Construction and Analysis*

::: words
| Word / symbol | Plain meaning |
|---|---|
| Biasing a FET | choosing $V_{GS}$ (and so $I_D$) and $V_{DS}$ so that the FET sits in the saturation region |
| $V_{GG}$ | separate gate supply used in **fixed bias** |
| $R_G$ | gate resistor (usually 1 MΩ); carries no dc current, only keeps the gate at a defined dc level and gives a high $Z_i$ |
| $R_S$ | source resistor: creates the negative $V_{GS}$ automatically (**self-bias**) |
| $V_G$ | gate voltage set by the divider $R_1$, $R_2$ |
| Network (bias) line | the straight line $V_{GS}=f(I_D)$ that the circuit imposes |
| Graphical solution | Q-point = where the bias line crosses the device's transfer (Shockley) curve |
| Mathematical solution | solving Shockley's equation together with the bias equation (a quadratic) |
| Common-gate (CG) | gate at ac ground, signal applied to the source |
:::

::: kid Two rules meet at one point
The JFET has its own rule: "for this $V_{GS}$ I let this much $I_D$ through" (the curved Shockley line). The circuit around it has its own rule too: "if this much $I_D$ flows, $V_{GS}$ must be this" (a straight line). Both must be true at the same time, so the FET settles where the curve and the line **cross**. That crossing is the Q-point. Drawing both and finding the crossing is the graphical method; the class says "use a scale in the exam".
:::

## 23.1 Relations that hold for every FET (class p. 11)

* **Gate current:** $I_G\approx0$ A (reverse-biased junction or insulated gate), so **no voltage drops across $R_G$**.
* **JFETs and D-MOSFETs:** $I_D=I_S$, and $I_D=I_{DSS}(1-V_{GS}/V_P)^2$.
* **E-MOSFETs:** $I_D=k(V_{GS}-V_T)^2$ (Chapter 24).

::: flag Class p. 11 (and slides p. 4): Shockley under "Enhancement type"
Both list $I_D=I_{DSS}(1-V_{GS}/V_P)^2$ under the E-MOSFET heading as well as $I_D=k(V_{GS}-V_T)^2$. Shockley's equation belongs to the **JFET and D-MOSFET**; the E-MOSFET obeys **only** $I_D=k(V_{GS}-V_T)^2$.
:::

### Two ways to find the Q-point

1. **Graphical** (slides' preferred method): plot the transfer curve with the four-point method (§22.4), draw the bias line, read the crossing.
2. **Mathematical**: substitute the bias equation into Shockley's equation, solve the quadratic, and keep the root with $V_P\le V_{GS}\le0$ (n-channel).

## 23.2 Fixed bias (class pp. 11–12)

{{fig c_jfet_fixed|JFET fixed bias: a separate supply $V_{GG}$ holds the gate negative through $R_G$; $R_D$ sets $V_{DS}$.|56}}

**Input loop:** $-V_{GG}-I_GR_G-V_{GS}=0$ (class writes $V_{GG}+I_GR_G+V_{GS}=0$ with $V_{GG}$ taken as negative) and $I_G=0$, so

$$\boxed{V_{GS}=-V_{GG}},\qquad I_D=I_{DSS}\left(1-\frac{V_{GG}}{|V_P|}\right)^2\ \ \text{(class: }I_D=I_{DSS}(1+V_{GG}/V_P)^2\text{ with }V_P<0).$$

**Output loop:** $\boxed{V_{DS}=V_{DD}-I_DR_D}$, $V_D=V_{DS}$, $V_S=0$, $V_G=V_{GS}$.

The bias line is a **vertical** line at $V_{GS}=-V_{GG}$. $R_G$ is there to protect the gate: if $V_{GG}$ were connected the wrong way round, the gate junction would be forward-biased and $R_G$ limits the current (slides p. 5).

**Disadvantage:** needs two supplies, and $I_D$ depends strongly on $I_{DSS}$ and $V_P$, which vary widely between devices.

::: ex Example 23.1: Fixed bias (class p. 12; Boylestad Ex. 7.1)
**Given:** $V_{DD}=16$ V, $R_D=2$ kΩ, $R_G=1$ MΩ, $V_{GG}=2$ V, $I_{DSS}=10$ mA, $V_P=-8$ V. **Find:** $V_{GS}$, $I_D$, $V_{DS}$.

**Step 1:** $V_{GS}=-V_{GG}=-2$ V.
**Step 2:** $I_D=10\left(1-\dfrac{-2}{-8}\right)^2=10\left(\dfrac34\right)^2=5.625$ mA.
**Step 3:** $V_{DS}=16-5.625\times2=4.75$ V.

**Answer:** $V_{GS}=-2$ V, $I_D=5.625$ mA, $V_{DS}=4.75$ V. (Class rounds $I_D$ to 5.6 mA and gets $V_{DS}=4.8$ V.)

**Check the region:** saturation needs $V_{DS}\ge V_{GS}-V_P=-2+8=6$ V. Here $V_{DS}=4.75$ V is a little below, so strictly the JFET is just inside the ohmic region and Shockley's value is an estimate. Textbooks (and the class) ignore this; in a design you would reduce $R_D$.
:::

{{fig p_fet_bias_q|Graphical Q-points: fixed bias (vertical line at $-V_{GG}$), self-bias (line through the origin with slope $-1/R_S$), divider bias (line starting at $V_G$ on the $V_{GS}$ axis).|100}}

## 23.3 Self-bias (class p. 13)

{{fig c_jfet_self|JFET self-bias: the gate is returned to ground through $R_G$; the drop $I_DR_S$ makes the source positive, so $V_{GS}$ is negative. One supply only.|54}}

**Input loop:** $-I_GR_G-V_{GS}-I_DR_S=0$ with $I_G=0$:

$$\boxed{V_{GS}=-I_DR_S}\qquad\Rightarrow\qquad I_D=I_{DSS}\left(1+\frac{I_DR_S}{V_P}\right)^2.$$

The bias line passes through the **origin** (at $I_D=0$, $V_{GS}=0$) and through ($-I_DR_S$, $I_D$) for any chosen $I_D$: the class picks $I_D=2$ mA → $V_{GS}=-2R_S$. A convenient second point is $I_D=I_{DSS}/2$, $V_{GS}=-I_{DSS}R_S/2$.

**Output loop:** $V_{DS}=V_{DD}-I_D(R_D+R_S)$, $V_S=I_DR_S$, $V_D=V_{DD}-I_DR_D$.

::: ex Example 23.2: Self-bias (Boylestad Ex. 7.2, slides pp. 15–17)
**Given:** $V_{DD}=20$ V, $R_D=3.3$ kΩ, $R_S=1$ kΩ, $R_G=1$ MΩ, $I_{DSS}=8$ mA, $V_P=-6$ V. **Find:** $I_D$, $V_{GS}$, $V_{DS}$.

**Step 1 (bias line):** $V_{GS}=-I_D\times1$ kΩ. Points: (0, 0) and ($-4$ V, 4 mA).
**Step 2 (mathematical):** $I_D=8\left(1-\dfrac{I_D}{6}\right)^2$ → $\tfrac{8}{36}I_D^2-\tfrac{11}{3}I_D+8=0$ → $0.2222I_D^2-3.667I_D+8=0$.
**Step 3:** $I_D=\dfrac{3.667\pm\sqrt{13.44-7.11}}{0.4444}=2.59$ mA or 13.9 mA. The second gives $V_{GS}=-13.9$ V, beyond $V_P$: **reject**.
**Step 4:** $V_{GS}=-2.59$ V; $V_{DS}=20-2.59(3.3+1)=8.87$ V; $V_S=2.59$ V; $V_D=11.46$ V.

**Answer:** $I_D\approx2.6$ mA, $V_{GS}\approx-2.6$ V, $V_{DS}\approx8.9$ V (the graphical reading on the slides is 2.6 mA, −2.6 V).
:::

### Effect of $R_S$ (slides p. 18)

{{fig p_rs_effect|Same JFET ($I_{DSS}=8$ mA, $V_P=-6$ V) with three source resistors. Small $R_S$ (steep line) → Q near $I_{DSS}$; large $R_S$ (flat line) → Q near $V_P$ and small $I_D$.|66}}

| $R_S$ | $I_D$ | $V_{GS}$ |
|---|---|---|
| 100 Ω | 6.39 mA | −0.64 V |
| 1 kΩ | 2.59 mA | −2.59 V |
| 10 kΩ | 0.46 mA | −4.57 V |

::: ex Example 23.3: Self-bias with bypass capacitor (slides p. 19, unsolved on the slide)
**Given:** $V_{DD}=16$ V, $R_D=3.9$ kΩ, $R_S=1.6$ kΩ (bypassed by 40 µF), $R_G=1$ MΩ, $I_{DSS}=6$ mA, $V_P=-3$ V. **Find:** the Q-point.

{{fig c_jfet_self_cs|Self-bias with $R_S$ bypassed by $C_S$: for dc the circuit is the same as self-bias (capacitors are open).|54}}

**Step 1:** $I_D=6\left(1-\dfrac{1.6I_D}{3}\right)^2$ → $1.7067I_D^2-7.4I_D+6=0$.
**Step 2:** $I_D=\dfrac{7.4\pm\sqrt{54.76-40.96}}{3.413}=\dfrac{7.4\pm3.715}{3.413}=1.08$ mA (or 3.26 mA, giving $V_{GS}=-5.2$ V < $V_P$: reject).
**Step 3:** $V_{GS}=-1.08\times1.6=-1.73$ V; $V_{DS}=16-1.08(3.9+1.6)=10.06$ V.

**Answer:** $I_D=1.08$ mA, $V_{GS}=-1.73$ V, $V_{DS}=10.06$ V.
:::

## 23.4 Voltage-divider bias (class p. 14)

{{fig c_jfet_vdiv|JFET voltage-divider bias: $R_1$, $R_2$ set a positive $V_G$; $R_S$ makes the source more positive still, so $V_{GS}=V_G-I_DR_S$ is negative.|56}}

Because $I_G=0$, $R_1$ and $R_2$ form an **unloaded** divider:

$$V_G=\frac{R_2}{R_1+R_2}V_{DD}.$$

**Input loop:** $V_G-V_{GS}-I_DR_S=0$:

$$\boxed{V_{GS}=V_G-I_DR_S},\qquad I_D=I_{DSS}\left(1-\frac{V_G-I_DR_S}{V_P}\right)^2.$$

The bias line crosses the $V_{GS}$ axis at $+V_G$ (where $I_D=0$) and the $I_D$ axis at $V_G/R_S$ (where $V_{GS}=0$).

**Output loop:** $V_{DS}=V_{DD}-I_D(R_D+R_S)$, $V_D=V_{DD}-I_DR_D$, $V_S=I_DR_S$.

Increasing $R_S$ flattens the line: lower $I_D$, more negative $V_{GS}$ (slides p. 23), and the Q-point becomes less sensitive to device spread: this is the most stable JFET bias.

::: ex Example 23.4: Divider bias (Boylestad Ex. 7.4, slides pp. 24–25)
**Given:** $V_{DD}=16$ V, $R_1=2.1$ MΩ, $R_2=270$ kΩ, $R_D=2.4$ kΩ, $R_S=1.5$ kΩ, $I_{DSS}=8$ mA, $V_P=-4$ V. **Find:** $V_G$, $I_D$, $V_{GS}$, $V_D$, $V_S$, $V_{DS}$, $V_{DG}$.

**Step 1:** $V_G=\dfrac{270}{2370}\times16=1.82$ V.
**Step 2 (line):** $I_D=0\Rightarrow V_{GS}=1.82$ V; $V_{GS}=0\Rightarrow I_D=1.82/1.5=1.21$ mA.
**Step 3 (crossing):** graphically $I_D\approx2.4$ mA, $V_{GS}\approx-1.8$ V (exact: 2.42 mA, −1.80 V).
**Step 4:** $V_D=16-2.4\times2.4=10.24$ V; $V_S=2.4\times1.5=3.6$ V.
**Step 5:** $V_{DS}=10.24-3.6=6.64$ V; $V_{DG}=10.24-1.82=8.42$ V.

**Answer:** $I_D\approx2.4$ mA, $V_{GS}\approx-1.8$ V, $V_{DS}\approx6.6$ V, $V_{DG}\approx8.4$ V (exact values: 2.42 mA, 6.58 V, 8.38 V).
:::

::: ex Example 23.5: Divider bias (slides p. 26, unsolved on the slide)
**Given:** $V_{DD}=18$ V, $R_1=910$ kΩ, $R_2=220$ kΩ, $R_D=2.2$ kΩ, $R_S=1.2$ kΩ, $I_{DSS}=8$ mA, $V_P=-6$ V. **Find:** the Q-point.

**Step 1:** $V_G=18\times\dfrac{220}{1130}=3.50$ V.
**Step 2:** $I_D=8\left(1-\dfrac{3.50-1.2I_D}{-6}\right)^2=8(1.584-0.2I_D)^2$. Solving: $I_D=4.27$ mA (the other root gives $V_{GS}<V_P$).
**Step 3:** $V_{GS}=3.50-4.27\times1.2=-1.62$ V.
**Step 4:** $V_{DS}=18-4.27(2.2+1.2)=3.49$ V; $V_D=8.61$ V, $V_S=5.12$ V.

**Answer:** $I_D=4.27$ mA, $V_{GS}=-1.62$ V, $V_{DS}\approx3.5$ V. **Check:** $V_{GS}-V_P=4.38$ V > $V_{DS}$, so this Q-point is at the edge of the ohmic region; the slide's design would work better with a smaller $R_D$.
:::

## 23.5 Common-gate configuration <span class="tag">extra</span>

{{fig c_jfet_cg|Common-gate: gate grounded, signal into the source through $C_1$, $R_S$ to $-V_{SS}$ (or to ground).|58}}

With the gate grounded and $R_S$ returned to $-V_{SS}$, the input loop gives $V_{GS}=V_{SS}-I_DR_S$ (a divider-type line with $V_G$ replaced by $V_{SS}$). With $V_{SS}=0$ it is ordinary self-bias: $V_{GS}=-I_DR_S$.

::: ex Example 23.6: Common-gate bias (Boylestad-type)
**Given:** $V_{DD}=12$ V, $R_D=1.5$ kΩ, $R_S=680\ \Omega$ to ground, $I_{DSS}=12$ mA, $V_P=-6$ V. **Find:** the Q-point.

**Step 1:** $V_{GS}=-0.68I_D$; $I_D=12(1-0.1133I_D)^2$ → $I_D=3.84$ mA.
**Step 2:** $V_{GS}=-2.61$ V; $V_D=12-3.84\times1.5=6.25$ V; $V_S=2.61$ V; $V_{DS}=3.64$ V.

**Answer:** $I_D\approx3.8$ mA, $V_{GS}\approx-2.6$ V, $V_{DS}\approx3.6$ V.
:::

## 23.6 Summary

| Bias | Bias equation | Line on transfer plot | $V_{DS}$ |
|---|---|---|---|
| Fixed | $V_{GS}=-V_{GG}$ | vertical | $V_{DD}-I_DR_D$ |
| Self | $V_{GS}=-I_DR_S$ | through origin, slope $-1/R_S$ | $V_{DD}-I_D(R_D+R_S)$ |
| Divider | $V_{GS}=V_G-I_DR_S$ | from $(V_G,0)$ to $(0,V_G/R_S)$ | $V_{DD}-I_D(R_D+R_S)$ |
| Common gate | $V_{GS}=V_{SS}-I_DR_S$ | as divider with $V_{SS}$ | $V_{DD}+V_{SS}-I_D(R_D+R_S)$ |

**Always check saturation:** $V_{DS}\ge V_{GS}-V_P$ (JFET, D-MOSFET) or $V_{DS}\ge V_{GS}-V_T$ (E-MOSFET). Otherwise the device is in the ohmic region and the square law does not apply.

::: trap Picking the right root
The quadratic always has two roots. Keep the one with $V_P\le V_{GS}\le0$ (n-JFET), equivalently $I_D\le I_{DSS}$. The other root lies on the "mirror" branch of the parabola that the real device does not have.
:::

::: watch
@yt ccyl1KVKy6E | Numericals on JFET DC Biasing / Fixed Bias JFET / Self Bias JFET/ Voltage Divider Bias JFET | Hari Mohan Rai | Hindi | length not checked | Fast-track 31 of 35 · covers Ch 23 JFET fixed, self, divider bias · then solve: Examples 23.1, 23.2, 23.4
:::


## 23.7 Practice

::: try Questions for Chapter 23
1. Why is $I_G=0$ in a JFET, and what does it mean for $R_G$?
2. Fixed bias: $V_{DD}=12$ V, $R_D=1.5$ kΩ, $V_{GG}=1.5$ V, $I_{DSS}=12$ mA, $V_P=-4$ V. Find $I_D$ and $V_{DS}$.
3. Self-bias: $V_{DD}=15$ V, $R_D=2$ kΩ, $R_S=0.5$ kΩ, $I_{DSS}=10$ mA, $V_P=-5$ V. Find the Q-point mathematically.
4. Divider bias: $V_{DD}=20$ V, $R_1=1.5$ MΩ, $R_2=500$ kΩ, $R_D=2$ kΩ, $R_S=2$ kΩ, $I_{DSS}=10$ mA, $V_P=-4$ V. Find $V_G$, $I_D$, $V_{GS}$, $V_{DS}$.
5. Explain, with a sketch, what happens to the Q-point of a self-biased JFET when $R_S$ is increased.
6. Design: choose $R_S$ for self-bias so that $I_D=4$ mA with $I_{DSS}=10$ mA, $V_P=-5$ V.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

The gate–channel junction is reverse-biased, so only a tiny leakage (nA) flows. With no current, there is no drop across $R_G$: the gate dc voltage equals whatever $R_G$ is returned to (ground or $-V_{GG}$), and $R_G$ can be very large (1 MΩ) for a high input impedance.
</details>

<details markdown="1"><summary>Solution 2</summary>

**Step 1:** $V_{GS}=-1.5$ V. **Step 2:** $I_D=12(1-1.5/4)^2=12(0.625)^2=4.69$ mA. **Step 3:** $V_{DS}=12-4.69\times1.5=4.97$ V.

**Answer:** 4.69 mA, 4.97 V.
</details>

<details markdown="1"><summary>Solution 3</summary>

**Step 1:** $I_D=10(1-0.1I_D)^2=10-2I_D+0.1I_D^2$ → $0.1I_D^2-3I_D+10=0$.
**Step 2:** $I_D=\dfrac{3\pm\sqrt{9-4}}{0.2}=\dfrac{3\pm2.236}{0.2}=3.82$ mA (or 26.2 mA: reject).
**Step 3:** $V_{GS}=-0.5\times3.82=-1.91$ V; $V_{DS}=15-3.82\times2.5=5.45$ V.

**Answer:** $I_D=3.82$ mA, $V_{GS}=-1.91$ V, $V_{DS}=5.45$ V.
</details>

<details markdown="1"><summary>Solution 4</summary>

**Step 1:** $V_G=20\times\dfrac{0.5}{2}=5$ V.
**Step 2:** $V_{GS}=5-2I_D$; $I_D=10\left(1+\dfrac{5-2I_D}{4}\right)^2=10(2.25-0.5I_D)^2$ → $2.5I_D^2-23.5I_D+50.625=0$.
**Step 3:** $I_D=\dfrac{23.5\pm\sqrt{552.25-506.25}}{5}=\dfrac{23.5\pm6.78}{5}=3.34$ mA (or 6.06 mA, giving $V_{GS}=-7.1$ V: reject).
**Step 4:** $V_{GS}=5-6.69=-1.69$ V; $V_{DS}=20-3.34\times4=6.63$ V.

**Answer:** $V_G=5$ V, $I_D=3.34$ mA, $V_{GS}=-1.69$ V, $V_{DS}=6.6$ V.
</details>

<details markdown="1"><summary>Solution 5</summary>

See §23.3 "Effect of $R_S$": the bias line gets flatter, so it meets the transfer curve lower down: $I_D$ falls and $V_{GS}$ moves towards $V_P$.
</details>

<details markdown="1"><summary>Solution 6</summary>

**Step 1:** $V_{GS}=V_P(1-\sqrt{I_D/I_{DSS}})=-5(1-\sqrt{0.4})=-5(0.3675)=-1.84$ V.
**Step 2:** $R_S=-V_{GS}/I_D=1.84/4=459\ \Omega$ (use 470 Ω).

**Answer:** $R_S\approx460\ \Omega$.
</details>
:::
