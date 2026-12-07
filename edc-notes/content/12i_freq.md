# Chapter 26: Frequency response of BJT amplifiers

*Class notes EDC End Notes, pp. 21–23 ("more in ppt") · filled from Boylestad Ch. 9 (decibels, Bode plots, full worked example) and the Hybrid-π slides*

::: words
| Word / symbol | Plain meaning |
|---|---|
| Frequency response | how the gain changes as the signal frequency changes |
| Mid-band | the flat middle range where capacitors are perfect shorts (coupling/bypass) or perfect opens (internal) |
| Low-frequency response | gain falls at low $f$ because the **coupling and bypass** capacitors are no longer shorts |
| High-frequency response | gain falls at high $f$ because the **internal** (junction, wiring, Miller) capacitances start shorting the signal |
| Cut-off (corner, −3 dB, half-power) frequency | where the gain has fallen to $0.707$ of mid-band |
| $f_L$, $f_H$ | lower and upper cut-off frequencies |
| Bandwidth BW | $f_H-f_L$ (≈ $f_H$) |
| Decibel (dB) | logarithmic gain unit: $20\log_{10}\vert A_v\vert $ |
| Bode plot | gain in dB against frequency on a log scale |
| $C_s$, $C_C$, $C_E$ | input coupling, output coupling and emitter bypass capacitors |
| $C_{be}$, $C_{bc}$, $C_{ce}$ | internal junction capacitances of the transistor |
| $C_{W_i}$, $C_{W_o}$ | wiring (stray) capacitances at input and output |
| Miller effect | a capacitor between input and output of an inverting amplifier looks $(1-A_v)$ times bigger at the input |
| $f_\beta$, $f_T$, $f_\alpha$ | frequencies where $h_{fe}$ falls by 3 dB, where $h_{fe}$ reaches 1, and where $h_{fb}$ falls by 3 dB |
:::

::: kid Why the gain droops at both ends
A capacitor is "a wire for fast signals, a wall for slow ones". The big coupling capacitors are meant to be wires; at very **low** frequencies they turn into walls and block the signal, so the gain drops. The tiny capacitors *inside* the transistor are meant to be walls; at very **high** frequencies they turn into wires that short the signal to ground, so the gain drops again. In between is the flat **mid-band**. Its edges, where the gain is 70.7 % of the middle, are $f_L$ and $f_H$.
:::

## 26.1 The RC high-pass section and the −3 dB point (class p. 21)

{{fig c_rc_highpass|An RC high-pass section: series $C$, shunt $R$. At high $f$, $X_C\to0$ and $V_o\to V_i$; at low $f$, $X_C$ is large and $V_o\to0$.|52}}

The output is the voltage across $R$:

$$V_o=\frac{R\,V_i}{R-jX_C}\quad\Rightarrow\quad|V_o|=\frac{R\,|V_i|}{\sqrt{R^2+X_C^2}},\qquad X_C=\frac1{2\pi fC}.$$

**Special case $X_C=R$:** $|V_o|=\dfrac{|V_i|}{\sqrt2}$, so $|A_v|=\dfrac1{\sqrt2}=0.707$. The frequency at which this happens is

$$\boxed{f_L=\frac{1}{2\pi RC}}.$$

In decibels: $G=20\log_{10}|A_v|=20\log_{10}\dfrac1{\sqrt2}=-3$ dB. At this point the output **power** is half the mid-band power ($0.707^2=0.5$), hence "half-power frequency".

::: flag Class p. 21: $V_o=\dfrac{RV_i}{R+X_C}$
The page writes $R+X_C$ in the denominator. $R$ and $X_C$ are 90° apart, so they must be added as phasors, $R-jX_C$, giving the magnitude $\sqrt{R^2+X_C^2}$ used on the very next line. Adding them as plain numbers would give $|A_v|=0.5$ at $X_C=R$, not 0.707.
:::

### Decibels and the Bode plot <span class="tag">extra</span>

| $\vert A_v\vert $ | 1 | 0.707 | 0.5 | 0.1 | 10 | 100 | 1000 |
|---|---|---|---|---|---|---|---|
| dB | 0 | −3 | −6 | −20 | +20 | +40 | +60 |

Below $f_L$ the gain of one RC section falls at **20 dB per decade** (6 dB per octave). A gain of 90 is $20\log90=39.1$ dB.

{{fig p_bode|Bode magnitude plot of a typical amplifier: flat mid-band, −3 dB at $f_L$ (coupling/bypass capacitors) and at $f_H$ (internal and Miller capacitances). BW = $f_H-f_L$.|74}}

## 26.2 Low-frequency response of the BJT amplifier (class pp. 21–22)

{{fig c_bjt_lowfreq|Voltage-divider CE amplifier with source resistance $R_s$ and load $R_L$. Three capacitors, $C_s$, $C_C$ and $C_E$, each make their own high-pass corner.|84}}

Each capacitor sees a Thevenin resistance; treat one capacitor at a time (the others as shorts) and use $f=1/2\pi RC$:

**Input coupling capacitor $C_s$:**

$$f_{L_S}=\frac{1}{2\pi(R_s+R_i)C_s},\qquad R_i=R_1\parallel R_2\parallel\beta r_e\ (\text{class: }R_i=R_1\parallel R_2\parallel h_{ie}).$$

**Output coupling capacitor $C_C$:**

$$f_{L_C}=\frac{1}{2\pi(R_L+R_o)C_C},\qquad R_o=R_C\parallel r_o\ (\text{class: }R_C\parallel1/h_{oe}).$$

**Emitter bypass capacitor $C_E$:**

$$f_{L_E}=\frac{1}{2\pi R_eC_E},\qquad R_e=R_E\parallel\left(\frac{R_s'}{\beta+1}+\frac{h_{ie}}{\beta+1}\right)\approx R_E\parallel\left(\frac{R_s'}{\beta}+r_e\right),\qquad R_s'=R_s\parallel R_1\parallel R_2.$$

($R_e$ is what $C_E$ sees looking back into the emitter: the base-side resistance divided by $\beta+1$.)

**Lower cut-off of the whole amplifier:**

$$\boxed{f_L=\max\left[f_{L_S},\ f_{L_C},\ f_{L_E}\right]}$$

(the highest corner dominates; usually $f_{L_E}$, because $R_e$ is only a few ohms).

::: flag Class p. 21: "Output (High Frequency)"
The line for $f_{L_C}$ is labelled "Output → (High Frequency)". $C_C$ is a coupling capacitor and belongs to the **low**-frequency response, like $C_s$ on the line above it.
:::

::: watch
@yt 0U8_zKX5yYE | BJT Common-Emitter Amplifier 📶 Low-Frequency Response 🎯 Coupling & Bypass Capacitors 👉 SCTC Method | CAN Education | English | length not checked | video 40 of 43, for §26.2 Low-frequency response of the BJT amplifier (class pp. 21–22)
:::

## 26.3 Miller effect (class p. 22)

{{fig c_miller|Miller's theorem: a feedback capacitor $C_f$ across an inverting amplifier of gain $A_v$ is equivalent to $C_{M_i}=(1-A_v)C_f$ at the input and $C_{M_o}=(1-1/A_v)C_f$ at the output.|90}}

The current through $C_f$ is $I=\dfrac{V_i-V_o}{X_{C_f}}=\dfrac{V_i(1-A_v)}{X_{C_f}}$. Seen from the input this is the current of a capacitor $(1-A_v)$ times bigger. Similarly from the output side:

$$\boxed{C_{M_i}=(1-A_v)C_f},\qquad\boxed{C_{M_o}=\left(1-\frac1{A_v}\right)C_f}.$$

For an inverting amplifier $A_v$ is negative and large: with $A_v=-90$, $C_{M_i}=91C_f$, while $C_{M_o}\approx C_f$. This is why the tiny $C_{bc}$ (a few pF) dominates the high-frequency response of a CE stage.

::: watch
@yt TiuXi-oy6Mo | Lecture 23 Miller effect & Miller Capacitance | Sumita Gupta | language not checked | length not checked | video 41 of 43, for §26.3 Miller effect (class p. 22)
:::

## 26.4 High-frequency response (class p. 22)

At high frequencies the coupling and bypass capacitors are perfect shorts, and the internal capacitances appear:

$$\boxed{C_i=C_{W_i}+C_{be}+C_{M_i}},\qquad\boxed{C_o=C_{W_o}+C_{ce}+C_{M_o}},\qquad C_{M_i}=(1-A_v)C_{bc},\ C_{M_o}\approx C_{bc}.$$

Each forms a **low-pass** corner with the Thevenin resistance it sees:

$$f_{H_i}=\frac{1}{2\pi R_{Th_i}C_i},\quad R_{Th_i}=R_s\parallel R_1\parallel R_2\parallel R_i;\qquad f_{H_o}=\frac{1}{2\pi R_{Th_o}C_o},\quad R_{Th_o}=R_C\parallel R_L\parallel r_o.$$

$$\boxed{f_H=\min\left[f_{H_i},\ f_{H_o}\right]}$$

(the lowest corner dominates), and the bandwidth is $\text{BW}=f_H-f_L\approx f_H$.

::: watch
@yt WVq76HDhTw0 | Lec-88 Introduction to High Frequency Analysis of BJT Amplifier / A E / R K Classes / Hindi / | R K Classes | Hindi | length not checked | video 42 of 43, for §26.4 High-frequency response (class p. 22)
:::

## 26.5 Variation of $h_{fe}$ with frequency (class p. 23)

From the hybrid-π model (Chapter 19), the CE current gain $h_{fe}$ (β) falls with frequency:

$$f_\beta\cong\frac{1}{2\pi\beta r_e(C_{be}+C_{bc})},\qquad\boxed{f_T\cong\beta f_\beta\approx h_{fe}\cdot\text{BW}},\qquad\boxed{f_\beta=f_\alpha(1-\alpha)}.$$

* $f_\beta$: −3 dB frequency of $h_{fe}$ (CE).
* $f_T$: frequency at which $h_{fe}=1$ (0 dB): the **gain–bandwidth product**.
* $f_\alpha$: −3 dB frequency of $h_{fb}=\alpha$ (CB). Since $1-\alpha=1/(\beta+1)$, $f_\alpha=(\beta+1)f_\beta\approx f_T$: the **CB configuration has a much wider bandwidth** than CE.

(See the figure in §19.6 for the plot of $h_{fe}$ against $f$.)

## 26.6 Complete worked example

::: ex Example 26.1: Full frequency response of a divider-bias CE amplifier (Boylestad-type)
**Given:** $V_{CC}=20$ V, $R_1=40$ kΩ, $R_2=10$ kΩ, $R_E=2$ kΩ, $R_C=4$ kΩ, $R_L=2.2$ kΩ, $R_s=1$ kΩ, $\beta=100$, $r_o=\infty$; $C_s=10\ \mu$F, $C_C=1\ \mu$F, $C_E=20\ \mu$F; $C_{be}=36$ pF, $C_{bc}=4$ pF, $C_{ce}=1$ pF, $C_{W_i}=6$ pF, $C_{W_o}=8$ pF. **Find:** $f_L$, $f_H$, BW, $f_\beta$, $f_T$.

**Step 1 (dc):** $V_B=20\times\dfrac{10}{50}=4$ V; $I_E=\dfrac{4-0.7}{2}=1.65$ mA; $r_e=\dfrac{26}{1.65}=15.76\ \Omega$; $\beta r_e=1.576$ kΩ.
**Step 2 (mid-band gain):** $R_C\parallel R_L=1.42$ kΩ; $A_v=-\dfrac{1419}{15.76}=-90$ (39.1 dB).
**Step 3 ($f_{L_S}$):** $R_i=40\parallel10\parallel1.576=1.32$ kΩ; $f_{L_S}=\dfrac{1}{2\pi(1+1.32)\text{k}\times10\ \mu}=6.9$ Hz.
**Step 4 ($f_{L_C}$):** $f_{L_C}=\dfrac{1}{2\pi(2.2+4)\text{k}\times1\ \mu}=25.7$ Hz.
**Step 5 ($f_{L_E}$):** $R_s'=1\parallel40\parallel10=0.889$ kΩ; $R_e=2000\parallel\left(\dfrac{889}{100}+15.76\right)=2000\parallel24.65=24.3\ \Omega$; $f_{L_E}=\dfrac{1}{2\pi\times24.3\times20\ \mu}=327$ Hz.
**Step 6:** $f_L=\max(6.9,\ 25.7,\ 327)=327$ Hz.
**Step 7 (Miller):** $C_{M_i}=(1+90)\times4=364$ pF; $C_{M_o}=(1+\tfrac1{90})\times4=4.04$ pF.
**Step 8:** $C_i=6+36+364=406$ pF; $C_o=8+1+4.04=13.0$ pF.
**Step 9:** $R_{Th_i}=1\parallel40\parallel10\parallel1.576=0.568$ kΩ; $f_{H_i}=\dfrac{1}{2\pi\times568\times406\text{ p}}=689$ kHz.
**Step 10:** $R_{Th_o}=1.42$ kΩ; $f_{H_o}=\dfrac{1}{2\pi\times1419\times13.0\text{ p}}=8.6$ MHz.
**Step 11:** $f_H=\min(689\text{ kHz},\ 8.6\text{ MHz})=689$ kHz; BW $\approx689$ kHz.
**Step 12:** $f_\beta=\dfrac{1}{2\pi\times1576\times40\text{ p}}=2.53$ MHz; $f_T=100\times2.53=253$ MHz.

**Answer:** $f_L\approx327$ Hz (set by $C_E$), $f_H\approx689$ kHz (set by the Miller capacitance at the input), BW ≈ 0.69 MHz, $f_\beta\approx2.5$ MHz, $f_T\approx250$ MHz. **Meaning:** to lower $f_L$, enlarge $C_E$ (the other two corners are already low); to raise $f_H$, reduce $C_{bc}$ or the gain, or use a CB/cascode stage that avoids the Miller multiplication.
:::

## 26.7 Practice

::: try Questions for Chapter 26
1. Show that at $X_C=R$ the gain of an RC high-pass section is 0.707 (−3 dB). Why is it called the half-power point?
2. Convert to dB: gains of 50, 0.25 and 1000.
3. Write the three low-frequency cut-off formulas for a CE amplifier and state which usually dominates and why.
4. State and prove Miller's theorem for the input capacitance.
5. A CE stage has $A_v=-120$, $C_{bc}=3$ pF, $C_{be}=20$ pF, $C_{W_i}=5$ pF, $R_{Th_i}=1$ kΩ. Find $C_i$ and $f_{H_i}$.
6. $h_{fe}=150$ and $f_T=300$ MHz. Find $f_\beta$ and $f_\alpha$.
7. In Example 26.1, $C_E$ is doubled to 40 µF. Find the new $f_L$.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

$|A_v|=R/\sqrt{R^2+X_C^2}=R/\sqrt{2R^2}=1/\sqrt2=0.707$; $20\log0.707=-3$ dB. Power ∝ $V^2$, and $0.707^2=0.5$.
</details>

<details markdown="1"><summary>Solution 2</summary>

$20\log50=34.0$ dB; $20\log0.25=-12.0$ dB; $20\log1000=60$ dB.
</details>

<details markdown="1"><summary>Solution 3</summary>

See §26.2. $f_{L_E}$ usually dominates because the resistance seen by $C_E$, $R_e\approx R_s'/\beta+r_e$, is only tens of ohms.
</details>

<details markdown="1"><summary>Solution 4</summary>

See §26.3: $I=(V_i-V_o)/X_{C_f}=V_i(1-A_v)/X_{C_f}$, which is the current of a capacitor $(1-A_v)C_f$ connected from input to ground.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** $C_{M_i}=121\times3=363$ pF. **Step 2:** $C_i=5+20+363=388$ pF. **Step 3:** $f_{H_i}=\dfrac1{2\pi\times1000\times388\text{ p}}=410$ kHz.

**Answer:** 388 pF, 410 kHz.
</details>

<details markdown="1"><summary>Solution 6</summary>

$f_\beta=f_T/h_{fe}=300/150=2$ MHz. $\alpha=150/151=0.9934$, $f_\alpha=f_\beta/(1-\alpha)=2\times151=302$ MHz.
</details>

<details markdown="1"><summary>Solution 7</summary>

$f_{L_E}=327/2=163.5$ Hz, still the largest, so $f_L\approx164$ Hz.
</details>
:::
