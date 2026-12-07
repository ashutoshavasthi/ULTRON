# Chapter 30: Errata, source coverage and glossary

## 30.1 Places where your material has a slip or two versions

Each item says what the source says, what is correct, and **what to write in the exam**.

| # | Where | What the source says | Correct / clean version | What to do |
|---|---|---|---|---|
| 1 | Class p. 29–30, half-wave rectifier problem | “$V_m/2=V_{rms}=55$ ⇒ $V_m=110$ V”; $V_{dc}$ written as 35.01 then 32 V; $P_{dc}=1.01$ | 55 V is the *secondary rms* of a sine ⇒ $V_m=55\sqrt2=77.8$ V. With 110 V: $V_{dc}=34.3$ V, $P_{dc}=1.18$ W. Efficiency (39.7 %), ripple (1.21), regulation (2 %) are independent of $V_m$ | Follow your teacher’s key, show the method (Ch. 14, Ex. 14.1) |
| 2 | Class p. 32 | $\eta=0.812/(1+2R_f/R_L)$ under $P_{ac}=I_{max}^2(R_f+R_L)/2$ | That $P_{ac}$ gives $0.812/(1+R_f/R_L)$ (centre-tap). The $2R_f$ version is the **bridge** | Label the circuit |
| 3 | Class p. 28 (two versions) | $W=0.00288\ldots$ and “0.8 µm” | Mixed SI and cm units. Correct $W=2.9\ \mu$m for the data (with $V_0=0.7$ V; 2.87 µm with the exact $V_0=0.634$ V) | Keep all SI or all cm |
| 4 | Current-densities notes, Ge diode problem | $N_D=4.111\times10^{-14}$ | $4.11\times10^{+14}\ \text{cm}^{-3}$ | Exponent sign slip |
| 5 | Same problem | $V_T=0.025$ V (class) vs 0.026 V (worksheet) | $V_0=0.149$ V / 0.1545 V; doubled 0.183 V / 0.1905 V | Quote the $V_T$ you use |
| 6 | Class p. 16 | Fermi level vs temperature assumes $N_c/N_D$ constant | Idealised; fine for the exam | Use $E_c-E_F\propto T$ |
| 7 | Class p. 17 / Current-densities | “minority hole concentration at the edge of the SCR” computed as $n_i^2/N_D$ | That is the equilibrium value; under forward bias it is multiplied by $e^{V/V_T}$ | Give $p_{n0}$ as taught |
| 8 | Different Diodes slide (LED) | Si and Ge “do not emit energy in the form of heat” and P/As are the LED materials | Si/Ge release the energy mostly as **heat**; LEDs use GaAs, GaP, GaAsP, InGaN… | Write the correct version |
| 9 | SCR/TRIAC slide, four modes | “sensitivity in mode 2 and 3 high … mode 1 more sensitive than 2 and 3” | Standard ranking: modes with gate polarity same as $MT_2$ (1 and 3) best, mode 2 weaker, mode 4 worst | Say mode 4 is least preferred |
| 10 | UJT | Class: $V_P=\eta V_{BB}$; slide: $V_P=V_D+\eta V_{BB}$ | Both valid; $V_D\approx0.7$ V | Use class form unless $V_D$ given |
| 11 | Class p. 37 (π-filter) | $X_{L1}=1/2\omega L_1$, $X_{L2}=1/2\omega L_2$ | These are $X_{C1}=1/2\omega C_1$, $X_{C2}=1/2\omega C_2$; $X_L=2\omega L$ | Write $X_C$ |
| 12 | Efficiency and ripple numbers | 40.5 / 40.6 %; 81.2 % ($8/\pi^2=81.06$ %); FWR $\gamma$ = 0.481 / 0.482 (exact 0.483); L-filter limit 0.48 (exact $\sqrt2/3=0.471$) | Rounding differences | Use the value in your source, state the exact expression |
| 13 | Class p. 48 | $A_v=-R_c/R_e$ (fixed bias) | Should be $-R_C/r_e$ (small $r_e$, the ac emitter resistance) | Use $r_e$ |
| 14 | Class p. 50 numerical | $A_v=-369.28$ with $C_E$ | $-R_C/r_e=-367$ with $r_e=5.99\ \Omega$ | Rounding of $r_e$ |
| 15 | Unit-I First part slides (Topic 2, “PN Junction” and V–I characteristics) | “Reverse voltage above 25 V destroys the junction”; “above 3 V the forward current increases sharply” | Device-specific loose statements: breakdown voltage depends on doping; forward current rises from the knee (0.3/0.7 V) | Do not quote as general facts |
| 16 | Two barrier numbers | 0.7/0.3 V (knee) vs 0.6/0.2 V (in $C_T=K/(V_B-V)^n$) | Knee vs built-in potential (related, not equal) | Use the pair the question gives |
| 17 | Class p. 40–41 | “Self-bias circuit (emitter bias)” | The slides call this **emitter bias**; it is the same circuit | Name it either way |
| 18 | Slide (Diff. Diodes) | “Output of LED ranges from 700 nm red, blue 400, infrared 830 nm” | Approximate; ranges in the table | Use the table |
| 19 | Emitter-bias / divider sums | Current gain $A_i\approx\beta$ | Exactly $\beta R_B/(R_B+Z_b)$ (current divider); $\approx\beta$ if $R_B\gg Z_b$ | State the assumption |
| 20 | 19-10-26 p. 4 | emitter-follower first attempt | crossed out and redone on p. 5 | Use p. 5 ($Z_o=R_E\parallel h_{ie}/h_{fe}$) |
| 21 | 19-10-26 p. 7 | "$R_{E2}\parallel R_2$" in the collector-feedback gain | $R_{F2}\parallel R_C$ | §18.10 (5) |
| 22 | 19-10-26 p. 8 | $r_{ce}=1/(h_{oe}-h_{fe}g_{b'c})$ | exact form has $(1+h_{fe})$; difference ≈2 % | Either is accepted; §19.5 |
| 23 | Hybrid-π slides p. 25 | algebra gives $f\ll3f_T$, text says "up to $f_T/3$" | working rule $f_T/3$ | §19.6 |
| 24 | Hybrid-π slides p. 11 vs p. 27 | $C_e$ "independent of $T$" vs "decreases with $T$" | decreases slightly ($C_e\propto g_m\propto1/T$) | §19.7 |
| 25 | End Notes p. 2 | "min $S=(\beta+1)/(1-\beta)$" | minimum $S=1$ (at $\partial I_B/\partial I_C=-1$) | $1\le S\le\beta+1$ |
| 26 | End Notes p. 3 | self-bias first gives $S=\beta+1$ | wrong first attempt; $S=\dfrac{\beta+1}{1+\beta R_E/(R_B+R_E)}$ | §20.3 |
| 27 | End Notes p. 4 | $\partial I_C/\partial I_B=-R_C/(R_B+R_C)$ | it is $\partial I_B/\partial I_C$ | Final $S$ is right |
| 28 | End Notes p. 6 | collector feedback, $I_B=0.8$ mA ⇒ $I_C=92$ mA on 9 V, 0.5 kΩ | impossible; with $I_B=0.08$ mA: $R_B=45.8$ kΩ, $S=51.7$ | Example 20.2 |
| 29 | End Notes p. 5 | $V_{CE}=13.326$ V | 13.26 V (rounding) | Example 20.1 |
| 30 | End Notes p. 11; FET DC slides p. 4 | Shockley's equation listed under E-MOSFET | E-MOSFET: only $I_D=k(V_{GS}-V_T)^2$ | §23.1 |
| 31 | End Notes p. 12 | $I_D=5.6$ mA, $V_{DS}=4.8$ V | exact 5.625 mA, 4.75 V | Example 23.1 |
| 32 | End Notes p. 21 | $V_o=RV_i/(R+X_C)$ | $RV_i/(R-jX_C)$, magnitude $/\sqrt{R^2+X_C^2}$ | §26.1 |
| 33 | End Notes p. 21 | $f_{L_C}$ labelled "Output (High Frequency)" | low-frequency (coupling capacitor) | §26.2 |
| 34 | FET Construction p. 27 | unit of $\mu$ "Siemens" | $\mu$ is dimensionless | §22.5 |
| 35 | FET DC slides p. 29 | Q-point read 1.7 mA, −4.3 V | exact 1.77 mA, −4.24 V | Graph reading; Example 24.2 |
| 36 | FET DC slides p. 38 | title "E-MOSFET Fixed Bias" | it is the feedback-bias Q-point | §24.7 |
| 37 | Sedra Ex. 7.5 (Small-signal slides) | $A_v=-3.04$ | $-2.97$ without rounding $v_{be}=0.011v_i$ | Example 19.1 |
| 38 | Lab manual p. 44 | FWR ripple factor 0.812 | 0.482 (0.812 is the efficiency) | §27.7 |
| 39 | Lab manual p. 41 | "$V_m=2V_{rms}$, $V_{rms}$ = output ac voltage" | find $V_m=\sqrt2\times$ secondary rms | §27.7 |
| 40 | CE lab sheet | "$R_B$ = max RPS voltage / collector current $I_E$" | divide by the base current $I_B$ | §27.6 |

## 30.2 Source coverage checklist

Every file you sent, and where its content lives in these notes.

| File | Pages | Content | Chapter(s) |
|---|---|---|---|
| **EDC-25-09-26** (class notes) | 54 | the timeline | all (map in §30.3) |
| **EDC Unit-I First part** | 70 | syllabus; energy bands; PN formation; PN diode; ratings; diode equation; capacitances; Zener; tunnel | 1, 2, 3, 4, 13 |
| **p-n Junction Diode** | 21 | intro, biasing, characteristics, equation, resistance, models, temperature, breakdown | 2, 3 |
| **EDC Different Diodes** | 22 | LED, varactor, tunnel diode | 4, 5, 6 |
| **SCR, TRIAC and DIAC** | 29 | SCR structure/working/characteristics; TRIAC construction/modes; DIAC | 8, 9 |
| **UJT and Photodiode** | 23 | UJT structure, equivalent circuit, working, characteristics; photodiode | 7, 10 |
| **EDC UJT** (scan) | 7 | UJT relaxation oscillator, frequency, numerical; conductivity of a semiconductor | 10, 11 |
| **EDC Current densities** | 20 | conductivity, carrier concentration, Fermi level, mass action, temperature; drift, diffusion, Einstein; junction numericals | 11, 12, 13 |
| **Formation of PN Junction** | 9 | charge/field/potential, Poisson, depletion width, band structure, contact potential | 13 |
| **PN Junction Energy Band Diagram** | 2 | band structure with $E_1,E_2,E_0$ | 13 |
| **Rectifiers** | 19 | HWR, CT-FWR, bridge analysis; merits/demerits | 14 |
| **half-wave rectifier** | 6 | rectifier types, HWR working, analysis | 14 |
| **EDC L-Filter** | 12 | filter principle, HWR/FWR with L, ripple factor, π filter, assignment | 15 |
| **EDC Pi-Filter** | 7 | π-filter operation and ripple-factor derivation | 15 |
| **ECE BJT FOT DU** | 22 | operating point, all DC bias configurations, examples, summary tables | 16, 17 |
| **AC Analysis re model of BJT** | 12 | ac model, $r_e$ model (CE, CB, CC), Early voltage, CE fixed bias | 16, 18 |
| **SCAN …122928063** | 3 | CE emitter-bias ac (unbypassed), numerical | 18 |
| **SCAN …130133488** | 2 | emitter-follower ac analysis | 18 |
| **SCAN …130213105** | 2 | collector DC-feedback ac analysis | 18 |
| **Photo 1** | – | BC547 output-characteristic set-up (fixed 5 V base source) | 27 |
| **Photo 2** | – | BC547 input/output characteristics test bench | 27 |
| **Photo 3** | – | self-bias CE amplifier with bypass capacitor | 18, 27 |
| **EDC 19-10-26** (class notes) | 8 | every CE circuit with the $h$-model; hybrid-π (Giacoletto) and conversion formulas | 18 (§18.10), 19 |
| **EDC Notes – End Notes** (class notes) | 24 | stability factors, 3 numericals, Darlington, FET/JFET, FET biasing, MOSFET, FET ac, frequency response, thermal runaway, compensation | 20–26 (map in §30.3) |
| **BJT Small Signals Model** | – | linearisation, $g_m$, $r_\pi$, $r_e$, hybrid-π and T models, procedure, Sedra Ex. 7.5 | 19 |
| **Hybrid-Pie-Model** | 27 | Giacoletto model, typical values, $C_e$/$C_c$, validity, parameter variation | 19, 26 |
| **Transistor Biasing, Compensation & Thermal Stability** | 41 | biasing, stability factors, merits/demerits of each circuit, thermal resistance | 20 |
| **FET Construction and Analysis** | 68 | JFET construction, operation, characteristics, parameters; MOSFETs; configurations | 22, 24, 25 |
| **Fet-Dc-Biasing** + **FET Biasing (Boylestad pages, pptx)** | 42 | JFET fixed/self/divider; D-MOSFET; E-MOSFET feedback/divider; examples | 23, 24 |
| **Mosfet_Final** | 25 | D- and E-MOSFET construction and operation, handling, CMOS inverter | 24 |
| **BJT-CB and CE Configuration** (lab sheets) | – | aim, apparatus, design, formulas, procedure, inferences | 27 |
| **Rectifier with and without Filter** (lab manual) | 10 | HWR/FWR with and without C, ripple, regulation, viva | 27 |

## 30.3 Class notes, page by page

| Page | Topic | Ch. |
|---|---|---|
| 1 | PN summary, diode equation, temperature, breakdown, Zener | 2, 3 |
| 2 | Tunnel diode: I–V, parameters, equivalent circuit | 4 |
| 3 | Tunnel applications; varactor; LED; photodiode (start) | 4, 5, 6, 7 |
| 4 | SCR: terminals, structure, two-transistor model, characteristic | 8 |
| 5 | SCR stages; TRIAC symbol, construction | 8, 9 |
| 6 | TRIAC V–I labels, operation, disadvantages | 9 |
| 7 | DIAC: symbol, working, V–I | 9 |
| 8 | UJT symbol, equivalent circuit, $\eta$, characteristic; photodiode | 10, 7 |
| 9 | UJT oscillator, waveforms, frequency | 10 |
| 10 | UJT numerical | 10 |
| 11–12 | conductivity; numerical | 11 |
| 13–14 | carrier concentration ($n$, $p$) | 11 |
| 15–16 | Fermi level; numericals; mass-action law | 11 |
| 17 | charge densities; extrinsic conductivity; numerical | 11 |
| 18 | temperature variation | 11 |
| 19–21 | drift, diffusion, Einstein, diffusion length | 12 |
| 21–25 | formation of PN junction; Poisson; $W$; bands; $V_0$ | 13 |
| 26–28 | numericals ($J$, $V_0$, $E_0$, $W$) | 11, 13 |
| 29–31 | rectifiers; HWR problem; PIV; $V_{dc}$, $V_{rms}$ | 14 |
| 32 | efficiency, ripple; filters list; HWR Fourier | 14, 15 |
| 33–35 | Fourier equivalents; L filter (HWR, FWR) | 15 |
| 36–38 | C filter; π filter; LC filter; numerical | 15 |
| 39 | Unit II: BJT, CE, Q-point, fixed bias | 16, 17 |
| 40–41 | dc analysis; self-bias | 17 |
| 42–43 | voltage divider (Thévenin, approximate); collector feedback | 17 |
| 44–45 | emitter follower; common base | 17 |
| 46 | ac analysis; $r_e$ model; Early voltage | 18 |
| 47–48 | fixed-bias ac; self-bias | 18 |
| 49–51 | without bypass; voltage-divider ac; follower | 18 |
| 52 | follower $Z_i,Z_o,A_v$ | 18 |
| 53–54 | hybrid model; fixed bias, self-bias | 18 |

### EDC 19-10-26

| Page | Topic | Ch. |
|---|---|---|
| 1 | fixed bias with the $h$-model | 18.10 |
| 2–3 | self-bias with and without $C_E$ | 18.10 |
| 3–4 | voltage-divider bias | 18.10 |
| 4–5 | emitter follower | 18.10 |
| 6–7 | collector dc feedback; Giacoletto model | 18.10, 19 |
| 8 | hybrid-π parameters from $h$-parameters; $C_c$, $C_e$ | 19 |

### EDC Notes – End Notes

| Page | Topic | Ch. |
|---|---|---|
| 1–4 | stability factors $S$, $S'$, $S''$; fixed, self, divider, collector feedback | 20 |
| 5–7 | numericals: divider, collector feedback, zener base | 20 |
| 7–8 | Darlington pair (self, divider); current mirror heading | 21 |
| 9–10 | FET features, types, n-JFET, Shockley, four points | 22 |
| 11–14 | FET biasing: fixed (with example), self, divider | 23 |
| 15 | JFET parameters $r_d$, $g_m$, $\mu$, $R_{DS}$, $P_D$ | 22 |
| 16 | MOSFET, CS/CG/CD, CMOS (in ppt) | 24 |
| 17–20 | FET ac model; CS fixed, self (bypassed/unbypassed), divider | 25 |
| 21–23 | frequency response: low, Miller, high, $f_\beta$, $f_T$ | 26 |
| 24 | thermal runaway; compensation | 20 |

## 30.4 Glossary

| Term | Meaning |
|---|---|
| Acceptor / donor | impurity that creates holes (P) / free electrons (N) |
| Anode / cathode | terminal where conventional current enters / leaves the diode |
| Avalanche | breakdown by carrier multiplication |
| Base | thin middle region of a BJT |
| Bias | dc voltage/current applied to fix the operating point |
| Bypass capacitor | capacitor that shorts a resistor for ac only |
| Breakover voltage ($V_{BO}$) | voltage at which an SCR/DIAC/TRIAC turns on without gate |
| Conduction band / valence band | upper (empty at 0 K) / lower (filled) allowed energy bands |
| Contact potential $V_0$ | built-in potential across the junction at equilibrium |
| Cut-in (knee) voltage | forward voltage at which the diode starts to conduct noticeably |
| Depletion region | carrier-free region around the junction |
| Diffusion | motion from high to low concentration |
| Drift | motion due to an electric field |
| Early voltage | extrapolation voltage $-V_A$ giving $r_o\approx V_A/I_{CQ}$ |
| Fermi level | energy where the occupation probability is ½ |
| Form factor | $I_{rms}/I_{dc}$ |
| Holding current | minimum current to keep an SCR/TRIAC on |
| Hole | vacancy in a bond acting as a positive carrier |
| Intrinsic / extrinsic | pure / doped semiconductor |
| Load line | straight line of allowed $(V_{CE},I_C)$ from the output loop |
| Majority / minority carriers | the more / less numerous carrier type |
| Mobility $\mu$ | drift velocity per unit field |
| Negative resistance | region where current falls as voltage rises |
| PIV | peak inverse voltage a diode must withstand |
| Q-point | quiescent (dc) operating point |
| Ripple factor $\gamma$ | rms of ac component ÷ dc component |
| Saturation (BJT) | both junctions forward biased, $V_{CE}\approx0.2$ V |
| Stand-off ratio $\eta$ | UJT $R_{B1}/(R_{B1}+R_{B2})$ |
| Thermal voltage $V_T$ | $kT/q=T/11600$ |
| Transition / diffusion capacitance | junction capacitance in reverse / forward bias |
| Tunnelling | quantum passage through a thin barrier |
