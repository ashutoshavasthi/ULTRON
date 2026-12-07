# Chapter 21: Darlington pair and current mirror

*Class notes EDC End Notes, pp. 7–8 · current mirror: heading only in class, filled from Boylestad / Sedra (tagged extra)*

::: words
| Word / symbol | Plain meaning |
|---|---|
| Darlington pair | two BJTs connected so that the **emitter current of the first is the base current of the second**; acts like one "super-β" transistor |
| $\beta_D$ | current gain of the whole pair, $\approx\beta_1\beta_2$ |
| $V_{BE,D}$ | base-to-emitter voltage of the pair $=V_{BE1}+V_{BE2}\approx1.4$–1.6 V |
| Multistage amplifier | an amplifier made of several transistor stages; a Darlington pair is a two-stage direct-coupled one |
| Current mirror | a circuit that **copies** a reference current into another branch |
| $I_{REF}$ | the reference current set by a resistor |
| Diode-connected transistor | a BJT with its collector tied to its base, so it behaves like a diode |
| Matched transistors | transistors with identical characteristics (same chip, same temperature) |
:::

::: kid A lever on a lever
One transistor multiplies the base current by β (say 100). In a Darlington pair the *amplified* current of the first transistor becomes the *input* of the second, which multiplies it by another 100. The pair behaves like a single transistor with β ≈ 100 × 100 = 10 000. A tiny trickle into the first base controls a big current in the second collector. A **current mirror** is a different trick: two identical transistors share the same $V_{BE}$, so whatever current you force through the first, the second copies.
:::

## 21.1 The Darlington connection (class p. 7)

{{fig c_darlington|Darlington pair: the emitter of $Q_1$ drives the base of $Q_2$; the collectors are joined. The three outside terminals act as one transistor's B, C and E.|44}}

### Current gain

With $I_{E1}=(\beta_1+1)I_{B1}$ and $I_{B2}=I_{E1}$:

$$I_C=I_{C1}+I_{C2}=\beta_1I_{B1}+\beta_2(\beta_1+1)I_{B1}=(\beta_1\beta_2+\beta_1+\beta_2)I_{B1}$$

$$\boxed{\beta_D=\beta_1\beta_2+\beta_1+\beta_2\approx\beta_1\beta_2}\qquad\text{(class: }\beta_D=\beta_1\beta_2\text{)}$$

If the two transistors are identical, $\beta_D\approx\beta^2$. Commercial Darlington packages (e.g. TIP120, 2N6282 series) have $\beta_D$ of 1000 to 20 000.

### Properties

| Property | Value | Why |
|---|---|---|
| Current gain | $\beta_1\beta_2$ (very high) | gains multiply |
| $V_{BE}$ | $V_{BE1}+V_{BE2}\approx1.4$–1.6 V | two junctions in series |
| Input impedance (follower) | $\approx\beta_DR_E$ (very high, MΩ) | $R_E$ is reflected by $\beta_D$ |
| Output impedance (follower) | very low | |
| $V_{CE(sat)}$ | about 0.9–1 V (higher than one BJT) | $Q_2$ cannot saturate fully: its $V_{CE}=V_{CE1}+V_{BE2}$ |
| Leakage | $I_{CEO1}$ is multiplied by $\beta_2$ | worse thermal stability |
| Speed | slower switching | $Q_1$ cannot pull charge out of $Q_2$'s base quickly |

**Uses:** emitter followers with very high input impedance (buffers), power-amplifier output stages, relay/motor/lamp drivers from logic outputs, touch and light sensors.

::: watch
@yt bmaVTagMVQk | Darlington pair transistor (BJT) amplifier, small signal gain, impedance (Hindi) | ELECTRONIC SOLUTION INDIA | Hindi | length not checked | video 30 of 43, for §21.1 The Darlington connection (class p. 7)
:::

## 21.2 Darlington self-bias (class p. 8)

{{fig c_darl_self|Darlington pair with base resistor $R_B$ from $V_{CC}$, collector resistor $R_C$ and emitter resistor $R_E$.|56}}

KVL around the input loop (class p. 8):

$$V_{CC}-I_{B1}R_B-V_{BE1}-V_{BE2}-I_{E2}R_E=0,\qquad I_{E2}\approx\beta_DI_{B1}$$

$$\boxed{I_{B1}=\frac{V_{CC}-V_{BE1}-V_{BE2}}{R_B+\beta_DR_E}},\qquad I_C\approx I_{E2}=\beta_DI_{B1},\qquad V_E=I_ER_E.$$

This is the single-transistor emitter-bias formula with $\beta\to\beta_D$ and $V_{BE}\to V_{BE1}+V_{BE2}$.

::: ex Example 21.1: Darlington emitter follower (Boylestad-type)
**Given:** $V_{CC}=18$ V, $R_B=3.3$ MΩ, $R_E=390\ \Omega$, collector straight to $V_{CC}$, $\beta_D=8000$, $V_{BE,D}=1.6$ V. **Find:** $I_B$, $I_E$, $V_E$, $V_{CE}$, $Z_i$, $A_v$.

**Step 1:** $I_B=\dfrac{18-1.6}{3.3\text{ M}+8000\times390}=\dfrac{16.4}{6.42\text{ M}}=2.55\ \mu$A.
**Step 2:** $I_E=\beta_DI_B=8000\times2.55\ \mu=20.4$ mA.
**Step 3:** $V_E=20.4\text{ m}\times390=7.97$ V; $V_{CE}=18-7.97=10.0$ V.
**Step 4 (ac):** $Z_b\approx\beta_DR_E=3.12$ MΩ; $Z_i=3.3\parallel3.12=1.60$ MΩ.
**Step 5:** $r_e$ of $Q_2=26/20.4=1.27\ \Omega$; $A_v\approx\dfrac{R_E}{R_E+r_e}=\dfrac{390}{391.3}=0.997$.

**Answer:** $I_B=2.55$ µA, $I_E=20.4$ mA, $V_E=7.97$ V, $V_{CE}=10$ V, $Z_i\approx1.6$ MΩ, $A_v\approx1$. **Meaning:** a 2.5 µA input controls 20 mA, and the input impedance is in megohms: a near-perfect buffer.
:::

## 21.3 Darlington with voltage-divider bias (class p. 8)

{{fig c_darl_vdiv|Darlington pair biased by the divider $R_1$, $R_2$, with $R_C$ and $R_E$.|56}}

Thevenin as usual: $R_{Th}=R_1\parallel R_2$, $V_{Th}=V_{CC}\dfrac{R_2}{R_1+R_2}$. Then

$$I_{B1}=\frac{V_{Th}-V_{BE1}-V_{BE2}}{R_{Th}+\beta_DR_E},\qquad I_E\approx\frac{V_{Th}-2V_{BE}}{R_E}\ \ (\text{since }\beta_DR_E\gg R_{Th}).$$

::: ex Example 21.2: Divider-biased Darlington
**Given:** $V_{CC}=12$ V, $R_1=470$ kΩ, $R_2=100$ kΩ, $R_C=2$ kΩ, $R_E=1$ kΩ, $\beta_1=\beta_2=100$ (take $\beta_D=10^4$), $V_{BE}=0.7$ V each. **Find:** $I_{B1}$, $I_C$, $V_{CE}$.

**Step 1:** $R_{Th}=\dfrac{470\times100}{570}=82.5$ kΩ; $V_{Th}=12\times\dfrac{100}{570}=2.105$ V.
**Step 2:** $I_{B1}=\dfrac{2.105-1.4}{82.5\text{ k}+10^4\times1\text{ k}}=\dfrac{0.705}{10.08\text{ M}}=70$ nA.
**Step 3:** $I_C\approx I_E=\beta_DI_{B1}=0.70$ mA (check: $(V_{Th}-1.4)/R_E=0.705$ mA).
**Step 4:** $V_{CE}=12-0.70\times(2+1)=9.9$ V.

**Answer:** $I_{B1}=70$ nA, $I_C=0.70$ mA, $V_{CE}=9.9$ V. **Meaning:** with $\beta_D=10^4$ the divider is almost unloaded, so $I_C$ is set purely by $V_{Th}$ and $R_E$, independent of β.
:::

::: trap Two $V_{BE}$ drops, not one
Every Darlington formula has $V_{BE1}+V_{BE2}\approx1.4$ V (or the data-sheet $V_{BE,D}$, often 1.6 V). Using 0.7 V is the commonest mistake.
:::

## 21.4 The current mirror <span class="tag">extra</span>

*Class notes p. 7 has only the heading "Current-Mirror Circuit"; the explanation below is from Boylestad §4.15 and Sedra–Smith Ch. 8.*

{{fig c_current_mirror|Basic BJT current mirror. $Q_1$ is diode-connected (collector tied to base); $Q_2$ has the same $V_{BE}$, so it copies the current: $I_O\approx I_{REF}$.|58}}

**How it works.** $Q_1$ and $Q_2$ are matched and share the same base–emitter voltage. $I_{REF}$ is forced through $Q_1$ by the resistor $R$:

$$I_{REF}=\frac{V_{CC}-V_{BE}}{R}.$$

Since $V_{BE1}=V_{BE2}$, the transistors carry equal collector currents $I_C$, and equal base currents $I_B=I_C/\beta$. KCL at the collector of $Q_1$:

$$I_{REF}=I_C+2I_B=I_C\left(1+\frac2\beta\right)\ \Rightarrow\ \boxed{I_O=I_C=\frac{I_{REF}}{1+2/\beta}\approx I_{REF}}$$

**Uses:** constant-current biasing in integrated circuits (op-amps), active loads, differential amplifiers. Advantage: one resistor sets many currents; the copy is independent of the load as long as $Q_2$ stays active.

::: ex Example 21.3: Current mirror
**Given:** $V_{CC}=12$ V, $R=11.3$ kΩ, $V_{BE}=0.7$ V, $\beta=100$. **Find:** $I_{REF}$ and $I_O$.

**Step 1:** $I_{REF}=\dfrac{12-0.7}{11.3}=1$ mA.
**Step 2:** $I_O=\dfrac{1}{1+2/100}=0.980$ mA.

**Answer:** $I_{REF}=1$ mA, $I_O=0.98$ mA (2 % error caused by the two base currents).
:::

## 21.5 Practice

::: try Questions for Chapter 21
1. Derive $\beta_D=\beta_1\beta_2+\beta_1+\beta_2$. When is $\beta_D\approx\beta_1\beta_2$ accurate?
2. Two transistors with $\beta_1=50$, $\beta_2=80$ form a Darlington pair. Find $\beta_D$ (exact and approximate).
3. Darlington self-bias: $V_{CC}=15$ V, $R_B=2$ MΩ, $R_E=470\ \Omega$, $\beta_D=5000$, $V_{BE,D}=1.4$ V. Find $I_B$, $I_E$ and $V_E$.
4. List three advantages and three disadvantages of the Darlington pair.
5. A current mirror uses $V_{CC}=10$ V and $\beta=50$. Choose $R$ for $I_{REF}=2$ mA and find $I_O$.
:::

::: soln Answers and full solutions
<details markdown="1"><summary>Solution 1</summary>

See §21.1. $\beta_1\beta_2$ dominates when both β are large: for $\beta_1=\beta_2=100$, $\beta_1\beta_2=10\,000$ and $\beta_1+\beta_2=200$ (2 %).
</details>

<details markdown="1"><summary>Solution 2</summary>

Exact: $50\times80+50+80=4130$. Approximate: $4000$ (3 % low).
</details>

<details markdown="1"><summary>Solution 3</summary>

**Step 1:** $I_B=\dfrac{15-1.4}{2\text{ M}+5000\times470}=\dfrac{13.6}{4.35\text{ M}}=3.13\ \mu$A.
**Step 2:** $I_E=5000\times3.13\ \mu=15.6$ mA.
**Step 3:** $V_E=15.6\text{ m}\times470=7.35$ V.

**Answer:** $I_B=3.13$ µA, $I_E=15.6$ mA, $V_E=7.35$ V.
</details>

<details markdown="1"><summary>Solution 4</summary>

Advantages: very high current gain; very high input impedance; very low output impedance; one package acts as a super-transistor. Disadvantages: $V_{BE}$ doubled (≈1.4 V); higher $V_{CE(sat)}$; amplified leakage and poorer thermal stability; slower switching.
</details>

<details markdown="1"><summary>Solution 5</summary>

**Step 1:** $R=\dfrac{10-0.7}{2\text{ m}}=4.65$ kΩ.
**Step 2:** $I_O=\dfrac{2}{1+2/50}=1.92$ mA.

**Answer:** $R=4.65$ kΩ, $I_O=1.92$ mA.
</details>
:::
