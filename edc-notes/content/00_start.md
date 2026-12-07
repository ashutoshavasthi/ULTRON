<div class="cover">
<div class="kicker">Electronic Devices &amp; Circuits</div>
<h1 class="notoc">EDC: The Complete Mastery Notes</h1>
<div class="sub">Unit I (diodes, special devices, semiconductor physics, rectifiers, filters) + Unit II (BJT biasing, AC analysis, hybrid-π, stability, Darlington) + FETs (JFET, MOSFET, CMOS, biasing, AC analysis) + frequency response + labs<br>Built from <b>every file you sent</b> (40 files: three sets of handwritten class notes, PDFs, slides and photos), in the order your class taught it.</div>
</div>

# Start here {.first}

::: kid How these notes work
Each chapter is built the same way, so you always know where you are:

1. **Words and symbols you need** (blue box, top of every chapter): every abbreviation and symbol used in that chapter, in plain English, *before* you meet it. Terms are also underlined with dots in the text: **hover or tap them** for the meaning.
2. **The kid version** (yellow box): the idea using an everyday picture, no maths.
3. **The real version**: exact definitions, diagrams and equations, with every step of each derivation shown.
4. **Worked examples** (green boxes): always in the same order: **Given → Find → Formula → Steps 1, 2, 3… → Answer → What it means**. No step is skipped, and every number is shown.
5. **Questions** (purple box) are **separate** from their **Answers and full solutions** (green box below). Try the questions first; then open the solutions, which are worked out step by step exactly like the examples.
:::

::: remember The colour code
🟨 yellow = simple picture &nbsp; 🟦 blue = words/symbols or formula &nbsp; 🟩 green = worked example or solution &nbsp; 🟪 purple = your practice questions &nbsp; 🟥 red = exam trap &nbsp; 🟧 orange = "check this": a slip or two versions in a slide or class solution &nbsp; <span class="tag">extra</span> = added from general textbook knowledge, not in your files.
:::

## The order of the course (your timeline)

Your three sets of handwritten class notes are the timeline: *EDC-25-09-26* (54 pages, Ch. 1–18), then *EDC 19-10-26* (8 pages, §18.10 and Ch. 19), then *EDC Notes – End Notes* (24 pages, Ch. 20–26). Chapters follow that order. Chapter 0 and Chapter 1 are extra "from zero" chapters so nothing later feels like magic.

| Ch. | Topic | Class notes pages | Other source files used |
|---|---|---|---|
| 0 | **Symbols, units and abbreviations decoder** (look things up here any time) | – | – |
| 1 | Foundations from zero: bands, electrons, holes, doping | background | Unit-I slides, Energy-band PDF |
| 2 | PN junction diode: bias, equation, temperature, resistance, models, capacitance, ratings, breakdown | 1 | *p-n Junction Diode*, *Unit-I First part* |
| 3 | Zener diode | 1 | *Unit-I First part* |
| 4 | Tunnel diode | 2–3 | *Unit-I First part*, *Different Diodes* |
| 5 | Varactor diode | 3 | *Different Diodes* |
| 6 | LED | 3 | *Different Diodes* |
| 7 | Photodiode and phototransistor | 3, 8 | *UJT and Photodiode* |
| 8 | SCR | 4–5 | *SCR, TRIAC and DIAC* |
| 9 | TRIAC and DIAC | 5–7 | *SCR, TRIAC and DIAC* |
| 10 | UJT and relaxation oscillator | 8–10 | *UJT and Photodiode*, *EDC UJT* scan |
| 11 | Conductivity, carriers, Fermi level, mass-action law, temperature | 11–18 | *Current densities* |
| 12 | Drift, diffusion, Einstein relation, diffusion length | 19–21 | *Current densities* |
| 13 | Formation of the PN junction, depletion width, contact potential | 21–28 | *Formation of PN Junction*, *Energy Band Diagram* |
| 14 | Rectifiers | 29–32 | *Rectifiers*, *half-wave rectifier* |
| 15 | Filters (L, C, LC, π) | 32–38 | *L-Filter*, *Pi-Filter* |
| 16 | BJT basics, regions, Q-point, load line (**Unit II**) | 39 | *ECE BJT FOT DU* |
| 17 | DC biasing circuits | 39–45 | *ECE BJT FOT DU* |
| 18 | AC analysis: $r_e$ model, hybrid model | 46–54 | *AC Analysis re model*, three SCAN files |
| 18 | §18.10 every CE circuit with the $h$-model | 19-10-26 pp. 1–7 | SCAN files |
| 19 | Small-signal and hybrid-π (Giacoletto) model | 19-10-26 pp. 7–8 | *BJT Small Signals Model*, *Hybrid-Pie-Model* |
| 20 | Bias stability, thermal runaway, compensation | End Notes pp. 1–6, 24 | *Transistor Biasing, Compensation & Thermal Stability* |
| 21 | Darlington pair and current mirror | End Notes pp. 7–8 | – |
| 22 | FET and the JFET | End Notes pp. 9–10, 15 | *FET Construction and Analysis* |
| 23 | JFET dc biasing | End Notes pp. 11–14 | *Fet-Dc-Biasing*, *FET Biasing* (pptx) |
| 24 | MOSFETs (D, E), handling, CMOS, MOSFET biasing | End Notes p. 16 | *Mosfet_Final*, *FET Construction*, *Fet-Dc-Biasing* |
| 25 | FET small-signal (ac) analysis | End Notes pp. 17–20 | *FET Construction* |
| 26 | Frequency response | End Notes pp. 21–23 | *Hybrid-Pie-Model* |
| 27 | The lab: BJT characteristics (BC547), CB/CE sheets, rectifiers | photos | 3 images, *CB and CE Configuration*, *Rectifier* lab manual |
| 28 | One-page formula sheet | all | |
| 29 | Mock exam | all | |
| 30 | Errata, coverage checklist, glossary | all | |
| T | Interactive calculators | all | |

## About "the book"

You did not upload a separate textbook, so "the book" here means the lecture PDFs and slide decks your teachers supplied. Where the slides follow the standard textbook (Boylestad, *Electronic Devices and Circuit Theory* for the BJT chapters) I follow it. Anything I added from general knowledge that is not in your files is tagged <span class="tag">extra</span>.

## The five things to memorise first

::: formula These unlock half the paper
$$V_T=\frac{T}{11600}\approx 26\ \text{mV at }300\text{ K}\qquad \eta=1\ (\text{Ge}),\ 2\ (\text{Si})$$
$$\text{Turn-on voltage: }0.3\text{ V (Ge)},\ 0.7\text{ V (Si)}\qquad\text{Reverse leakage doubles every }10^\circ\text{C}$$
$$V_{BE}\approx0.7\text{ V},\qquad I_C=\beta I_B,\qquad I_E=(\beta+1)I_B,\qquad r_e=\frac{26\text{ mV}}{I_E}$$
Do not worry if some symbols are new: Chapter 0 explains every one.
:::

## Study plan

::: remember Suggested order
1. **Day 1:** Ch. 0, 1, 2, 3 and then 11, 12, 13 (semiconductor physics and the diode).
2. **Day 2:** Ch. 4–10 (special devices): mostly definitions, symbols, curves and one or two formulas each. Make one flash-card per device.
3. **Day 3:** Ch. 14–15 (rectifiers, filters): the numerical problems live here.
4. **Day 4:** Ch. 16–18 (transistors): bias formulas first, then AC.
5. **Day 5:** Ch. 19–21 (hybrid-π, stability factors, Darlington): learn the derivation of $S$ and the conversion formulas.
6. **Day 6:** Ch. 22–25 (FETs): Shockley's equation, the bias lines, then the ac formulas.
7. **Day 7:** Ch. 26 (frequency response) and Ch. 27 (lab, viva answers).
8. **Last day:** Ch. 28 (formula sheet) and Ch. 29 (mock exam, Parts A–D), timed.
:::

## The 10-hour full-course plan (43 videos)

::: remember Only 10 hours, but every topic? Do exactly this
**Full coverage:** every chapter from 1 to 27 has at least one ▶ video in a **Watch** box at the end of its section, and the notes cover every topic in the syllabus. **Speed:** watch at 1.5× and read only the **words**, **kid**, **formula** and **remember** boxes, the figures and **one** worked example per hour. Leave the long derivations, extra examples and practice questions for revision if time is left.

| Hour | Chapters | Videos | Do this one example |
|---|---|---|---|
| 1 | 1–2 Semiconductors, PN diode | 1–5: doping, drift/diffusion, V–I curve, diode equation, breakdown | Example 2.3 (silicon diode current) |
| 2 | 3–7 Zener, tunnel, varactor, LED, photodiode | 6–10 | Example 3.1 (choosing $R_S$) |
| 3 | 8–13 SCR, TRIAC, DIAC, UJT, Fermi level, junction | 11–17 | §10.5 oscillator frequency; learn each device's curve shape |
| 4 | 14–15 Rectifiers, filters | 18–21: half-wave analysis, bridge, capacitor filter, π filter | one problem from §14.6, then table §15.7 |
| 5 | 16–17 BJT DC | 22–24: load line, fixed bias, divider bias | Example 17.4 (divider bias) |
| 6 | 18–19 BJT AC, hybrid-π | 25–27: $r_e$ model, $h$-parameter CE, hybrid-π | summary table §18.11 |
| 7 | 20–21 Stability, Darlington | 28–30: $S$ for divider bias, thermal runaway, Darlington | Example 20.1 |
| 8 | 22–24 JFET, bias, MOSFET, CMOS | 31–37 | Example 23.1 (fixed bias) |
| 9 | 25–27 FET ac, frequency response, lab | 38–43: CS amplifier, source follower, low frequency, Miller, high frequency, CE characteristics | Example 26.1 |
| 10 | 28–29 | none | Formula sheet (Ch. 28), then Mock Part A + one Part B/D question, timed |

Video lengths could not be checked automatically. Most are single-topic lectures of roughly 5–20 minutes, so 43 videos at 1.5× take about 5–6 hours, which leaves about 4 hours for reading. If one runs long, jump to its worked example. If you fall behind, read that hour's boxes and skip its videos: the notes alone cover the full syllabus.
:::

::: flag Read once
I compared every class solution with the slides and re-did the arithmetic. A handful of class numericals contain slips (for example the half-wave rectifier problem treats a 55 V rms secondary as a 110 V peak). Each is explained where it occurs and collected in Chapter 30. **In the exam follow the method your teacher used, but know why the clean answer differs.**
:::
