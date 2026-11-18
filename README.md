# Reproducing data in "Homeostatic scaling is driven by a translation-dependent degradation axis that recruits miRISC remodeling" with a random number generator

**Summary**

- 192 cells of S1 Data (sheets Fig 7E, 7F, 9F, 9G, 10B, 10C, 11B, 11C; mEPSC amplitudes and frequencies) are reproduced exactly by one seeded random-number stream.
- Recipe: NumPy's legacy Mersenne Twister with seed 5489 (MATLAB's default `rand` stream). Each column is `a + b * u` over a consecutive slice of the draws. The 14 columns of Fig 9F, 9G, 7E and 7F take draws 878–1021 in sheet order with no gap. The Control columns of Fig 10B, 10C, 11B and 11C reuse draws 890–901 and 915–926.
- In Fig 7E, 7F, 9F and 9G the 144 cells match to the 15 digits Excel stores, using constants of only 4–10 digits. The paper calls the sheets "the underlying numerical data" and the values recorded mEPSCs; it does not say they were generated.
- The paper's quoted effect sizes (for example "3.43 ± 0.16 pA for shRNA#1") recompute from these columns.
- Not explained: 12 other columns (186 values) in Fig 10B, 10C, 11B and 11C are not on the stream, and draws 0–877 appear nowhere in the workbook.

## Paper

Balakumar Srinivasan, Sarbani Samaddar, Sivaram V. S. Mylavarapu, James P. Clement, Sourav Banerjee. "Homeostatic scaling is driven by a translation-dependent degradation axis that recruits miRISC remodeling". *PLoS Biology* 19(11): e3001432 (2021). DOI: [10.1371/journal.pbio.3001432](https://doi.org/10.1371/journal.pbio.3001432). Europe PMC: [PMC8610276](https://europepmc.org/article/PMC/PMC8610276).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

S1 Data (`pbio.3001432.s007.xlsx`, PMC Open Access): "Excel spreadsheet containing, in separate sheets, the underlying numerical data and statistical analysis for figure panels 1B, 1C, 1E, 1F, 2C, 2D, 2F, 2G, 3H, 5E, 5F, 6B, 6C, 6E, 7B, 7C, 7E, 7F, 8B, 8C, 8E, 8F, 9B, 9D, 9F, 9G, 10B, 10C, 10E, 10F, 11B, 11C, 12E, 12F, 13B, 13D, 13E, 13F, 13G, 13H, and 13I." Each sheet has one column per condition, then rows "Mean Average", "Standard Deviation" and "Standard Error".

What the paper says the values are (Results): "we measured miniature excitatory postsynaptic currents (mEPSCs) from cultured hippocampal neurons (days in vitro (DIV) 18 to 24)". Caption, Fig 7: "(E) Mean mEPSC amplitude. (F) Mean mEPSC frequency. n = 8–9". Methods (Electrophysiology): "All data were acquired and analyzed using pClamp10.5 software (Molecular Devices) and custom Matlab filtering algorithms." Data Availability: a figshare link only. The article contains no statement that these values were simulated or generated. The CSV is the transcription of the eight sheets with the paper's column names.

## Finding

```matlab
rng('default');                    % Mersenne Twister, seed 5489
u = rand(1022, 1);                 % draws 0-1021 (1-based u(1)-u(1022)); each column takes the next unused draws

% Fig 9F (mEPSC amplitudes), in stream order: #2, Control, #1
fig9F_MOV10_2 = 6.4883  + 0.865102     * u(879:890);    % draws 878-889, 12 cells
fig9F_Control = 10.4527 + 1.4056908661 * u(891:902);    % draws 890-901, 12 cells
fig9F_MOV10_1 = 7.0598  + 1.279744     * u(903:915);    % draws 902-914, 13 cells

% Fig 9G (mEPSC frequencies), in stream order: Control, #2, #1
fig9G_Control = 5.5565  + 0.740868     * u(916:927);    % draws 915-926, 12 cells
fig9G_MOV10_2 = 5.1324  + 2.370554     * u(928:939);    % draws 927-938, 12 cells
fig9G_MOV10_1 = 4.9856  + 0.69189      * u(940:952);    % draws 939-951, 13 cells

% Fig 7E (mEPSC amplitudes): Vehicle, Bicuculline, Rapamycin, Bicuculline+Rapamycin
fig7E_Vehicle     = 10.115  + 1.348668 * u(953:961);    % draws 952-960, 9 cells
fig7E_Bicuculline = 6.5775  + 0.877    * u(962:969);    % draws 961-968, 8 cells
fig7E_Rapamycin   = 10.5126 + 1.589358 * u(970:978);    % draws 969-977, 9 cells
fig7E_BicRapa     = 9.0523  + 1.28019  * u(979:987);    % draws 978-986, 9 cells

% Fig 7F (mEPSC frequencies), same order as Fig 7E
fig7F_Vehicle     = 4.23    + 0.564    * u(988:996);    % draws 987-995, 9 cells
fig7F_Bicuculline = 5.005   + 0.667334 * u(997:1004);   % draws 996-1003, 8 cells
fig7F_Rapamycin   = 4.752   + 1.9008   * u(1005:1013);  % draws 1004-1012, 9 cells
fig7F_BicRapa     = 4.643   + 0.656622 * u(1014:1022);  % draws 1013-1021, 9 cells

% Control columns re-listed in later sheets: draws 890-901 and 915-926, printed to 5 and 6 decimals
c_amp  = 10.4527   + 1.405693  * u(891:902);            % amplitudes
c_freq = 5.5565003 + 0.7408677 * u(916:927);            % frequencies
fig10B_Control = round(c_amp  * 1e5) / 1e5;             % Fig 10B Control RNAi, 12 cells
fig11B_Control = round(c_amp  * 1e5) / 1e5;             % Fig 11B Control RNAi, 12 cells (same as Fig 10B)
fig10C_Control = round(c_freq * 1e6) / 1e6;             % Fig 10C Control RNAi, 12 cells
fig11C_Control = round(c_freq * 1e6) / 1e6;             % Fig 11C Control RNAi, 12 cells (same as Fig 10C)

disp([fig9F_Control, fig10B_Control]);                  % Fig 9F Control and its re-listed copy
```

- **Ranges.** Draws are uniform on [0,1); each column maps them to its own range, such as 6.4883–7.3534 (Fig 9F MOV10 RNAi #2) or 4.23–4.794 (Fig 7F Vehicle). All constants are in `replay.py`.
- **Order.** Sheets are drawn in the order Fig 9F, 9G, 7E, 7F. Within a sheet the order is not left to right (Fig 9F: #2, Control, #1; Fig 7E and 7F: Vehicle, Bicuculline, Rapamycin, Bicuculline+Rapamycin).
- **Re-listed columns.** The Control columns of Fig 10B and 11B are identical, as are those of 10C and 11C. They use the Fig 9F / 9G Control draws (890–901, 915–926), printed to 5 and 6 decimals, and are not exact roundings of the Fig 9F / 9G cells (observation 4).

Run `python replay.py`; it prints `192 of 192 cells reproduced (S1 Data: Fig 7E, 7F, 9F, 9G, 10B, 10C, 11B, 11C).` `octave --no-gui --quiet replay.m` prints `192 of 192 cells reproduced in MATLAB/Octave.`

## Published vs generated values

Full-precision cells (Fig 9F, 9G, 7E, 7F) are shown to 8 decimals; the cells hold 13–14. The re-listed Control columns are shown as printed (5 or 6 decimals). Row `n` of a column is stream position (first position + n − 1). `compare.csv` has every cell with the exact generated value and the difference.

<table>
<tr><th rowspan="2">row</th><th colspan="2">Fig 9F<br>MOV10 RNAi #2</th><th colspan="2">Fig 9F<br>Control RNAi</th><th colspan="2">Fig 9F<br>MOV10 RNAi #1</th><th colspan="2">Fig 9G<br>Control RNAi</th><th colspan="2">Fig 9G<br>MOV10 RNAi #2</th><th colspan="2">Fig 9G<br>MOV10 RNAi #1</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>6.59773529</td><td>6.59773529</td><td>11.23389575</td><td>11.23389575</td><td>7.38970809</td><td>7.38970809</td><td>5.81637927</td><td>5.81637927</td><td>6.89264389</td><td>6.89264389</td><td>5.51413335</td><td>5.51413335</td></tr>
<tr><td>2</td><td>6.60448606</td><td>6.60448606</td><td>10.71195672</td><td>10.71195672</td><td>7.56760155</td><td>7.56760155</td><td>6.06439147</td><td>6.06439147</td><td>6.13830852</td><td>6.13830852</td><td>5.51097102</td><td>5.51097102</td></tr>
<tr><td>3</td><td>6.57359395</td><td>6.57359395</td><td>10.75074982</td><td>10.75074982</td><td>7.15449436</td><td>7.15449436</td><td>5.77442531</td><td>5.77442531</td><td>6.15021108</td><td>6.15021108</td><td>5.49804699</td><td>5.49804699</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td>last</td><td>7.09665982</td><td>7.09665982</td><td>10.69227474</td><td>10.69227474</td><td>8.17459923</td><td>8.17459923</td><td>5.97014083</td><td>5.97014083</td><td>5.70246703</td><td>5.70246703</td><td>5.44638990</td><td>5.44638990</td></tr>
<tr><td>cells</td><td colspan="2">12</td><td colspan="2">12</td><td colspan="2">13</td><td colspan="2">12</td><td colspan="2">12</td><td colspan="2">13</td></tr>
<tr><td>stream positions</td><td colspan="2">878–889</td><td colspan="2">890–901</td><td colspan="2">902–914</td><td colspan="2">915–926</td><td colspan="2">927–938</td><td colspan="2">939–951</td></tr>
</table>

<table>
<tr><th rowspan="2">row</th><th colspan="2">Fig 7E<br>Vehicle</th><th colspan="2">Fig 7E<br>Bicuculline</th><th colspan="2">Fig 7E<br>Rapamycin</th><th colspan="2">Fig 7E<br>Bicuculline+Rapamycin</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>11.32123433</td><td>11.32123433</td><td>7.23403875</td><td>7.23403875</td><td>10.91850096</td><td>10.91850096</td><td>9.61562917</td><td>9.61562917</td></tr>
<tr><td>2</td><td>10.81166553</td><td>10.81166553</td><td>6.68290401</td><td>6.68290401</td><td>10.54523870</td><td>10.54523870</td><td>9.38209453</td><td>9.38209453</td></tr>
<tr><td>3</td><td>11.06271211</td><td>11.06271211</td><td>7.03796461</td><td>7.03796461</td><td>11.98065122</td><td>11.98065122</td><td>10.01493425</td><td>10.01493425</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td>last</td><td>11.20634734</td><td>11.20634734</td><td>6.73600702</td><td>6.73600702</td><td>11.43028609</td><td>11.43028609</td><td>9.87425985</td><td>9.87425985</td></tr>
<tr><td>cells</td><td colspan="2">9</td><td colspan="2">8</td><td colspan="2">9</td><td colspan="2">9</td></tr>
<tr><td>stream positions</td><td colspan="2">952–960</td><td colspan="2">961–968</td><td colspan="2">969–977</td><td colspan="2">978–986</td></tr>
</table>

<table>
<tr><th rowspan="2">row</th><th colspan="2">Fig 7F<br>Vehicle</th><th colspan="2">Fig 7F<br>Bicuculline</th><th colspan="2">Fig 7F<br>Rapamycin</th><th colspan="2">Fig 7F<br>Bicuculline+Rapamycin</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>4.46634324</td><td>4.46634324</td><td>5.63956417</td><td>5.63956417</td><td>5.99217900</td><td>5.99217900</td><td>5.19558687</td><td>5.19558687</td></tr>
<tr><td>2</td><td>4.45038981</td><td>4.45038981</td><td>5.30127238</td><td>5.30127238</td><td>5.90196621</td><td>5.90196621</td><td>5.12511137</td><td>5.12511137</td></tr>
<tr><td>3</td><td>4.69030302</td><td>4.69030302</td><td>5.04505260</td><td>5.04505260</td><td>5.48807612</td><td>5.48807612</td><td>5.01794815</td><td>5.01794815</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td>last</td><td>4.58851302</td><td>4.58851302</td><td>5.15459726</td><td>5.15459726</td><td>5.45598539</td><td>5.45598539</td><td>4.88829021</td><td>4.88829021</td></tr>
<tr><td>cells</td><td colspan="2">9</td><td colspan="2">8</td><td colspan="2">9</td><td colspan="2">9</td></tr>
<tr><td>stream positions</td><td colspan="2">987–995</td><td colspan="2">996–1003</td><td colspan="2">1004–1012</td><td colspan="2">1013–1021</td></tr>
</table>

<table>
<tr><th rowspan="2">row</th><th colspan="2">Fig 10B<br>Control RNAi</th><th colspan="2">Fig 11B<br>Control RNAi</th><th colspan="2">Fig 10C<br>Control RNAi</th><th colspan="2">Fig 11C<br>Control RNAi</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>11.23390</td><td>11.23390</td><td>11.23390</td><td>11.23390</td><td>5.816379</td><td>5.816379</td><td>5.816379</td><td>5.816379</td></tr>
<tr><td>2</td><td>10.71196</td><td>10.71196</td><td>10.71196</td><td>10.71196</td><td>6.064392</td><td>6.064392</td><td>6.064392</td><td>6.064392</td></tr>
<tr><td>3</td><td>10.75075</td><td>10.75075</td><td>10.75075</td><td>10.75075</td><td>5.774426</td><td>5.774426</td><td>5.774426</td><td>5.774426</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td>last</td><td>10.69228</td><td>10.69228</td><td>10.69228</td><td>10.69228</td><td>5.970141</td><td>5.970141</td><td>5.970141</td><td>5.970141</td></tr>
<tr><td>cells</td><td colspan="2">12</td><td colspan="2">12</td><td colspan="2">12</td><td colspan="2">12</td></tr>
<tr><td>stream positions</td><td colspan="2">890–901</td><td colspan="2">890–901</td><td colspan="2">915–926</td><td colspan="2">915–926</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **One stream, no gaps.** The 14 columns occupy draws 878–1021, 144 consecutive draws, each block starting where the previous one ended.
2. **Summary rows are computed from the listed cells.** For all 30 columns the sheet's Mean Average, Standard Deviation (n − 1) and Standard Error equal the values recomputed from the cells (largest relative difference 4.7e-13). The Fig 10B/10C/11B/11C statistics use the printed 4–6 decimal cells.
3. **The paper's quoted effect sizes follow from these columns.** Difference of means ± √(SEM₁² + SEM₂²): Fig 9F Control − MOV10 #1 = 3.43 ± 0.16 and − #2 = 4.35 ± 0.14; Fig 7E Bicuculline+Rapamycin − Bicuculline = 2.76 ± 0.13; Fig 11B Trim32 RNAi + Bicuculline − Control + Bicuculline = 2.82 ± 0.23; Trim32 RNAi − Control = 1.65 ± 0.25. All match the Results text. Group sizes match the captions' n.
4. **Control columns in later sheets are not exact copies.** Fig 10B Control differs from the Fig 9F Control by up to 5.3e-06; 1 of 12 cells differs from the 5-decimal rounding of the Fig 9F cell. Fig 10C vs Fig 9G: up to 6.9e-07, 3 of 12 cells differ from the 6-decimal rounding. A slightly different map (`10.4527 + 1.405693 u`; `5.5565003 + 0.7408677 u`) reproduces them all.
5. **Constants.** `b/a` equals 2/15 (within 3e-6) in 6 of the 14 full-precision columns, 0.4 in Fig 7F Rapamycin, and takes other values elsewhere (printed by `checks.py`).
6. **ANOVA.** One-way ANOVA per sheet: F = 203.8 (Fig 7E), 18.7 (7F), 508.0 (9F), 14.6 (9G), 149.2 (10B), 3.0 (10C, p = 0.037), 184.7 (11B), 1.6 (11C, p = 0.19).
7. **Repeated values in the columns that are not on the stream.** The 12 other columns of Fig 10B, 10C, 11B, 11C hold 186 values, 132 distinct; the value 5.0316 occurs 6 times, and the run 5.0316, 5.791, 5.1949 occurs 4 times (Fig 10C Mov10 RNAi #1 + Bicuculline; Fig 11C Trim32 RNAi; Fig 11C Trim32 RNAi + Bicuculline, twice).
8. **Whole-workbook scan.** Of 478 runs of 4 or more numbers in the 41 sheets, 18 correlate above 0.99999 with a slice of draws 0–2999: exactly the 18 columns above (14 + 4). Two further 4-value rows in Fig 12F do not fit to the printed precision. The CSV equals the workbook cell for cell.

## Not explained

- **Draws 0–877.** No column in S1 Data sits on them (check 8, draws 0–2999). The program may have drawn values for something not in this workbook, or discarded them.
- **12 columns (186 values) of Fig 10B, 10C, 11B and 11C** (Control + Bicuculline, Mov10 RNAi #1/#2 + Bicuculline, Trim32 RNAi, Trim32 RNAi + Bicuculline; amplitudes and frequencies). Their best correlation with any slice of draws 0–29999 is ≤ 0.92 (check 7), and `rngdetect screen` on them found no match (`screen/`). They are 4-decimal values with repeats (check 7). Whether they are recorded values is not determined here.
- **Where the constants come from.** The maps are short decimals (for instance `6.4883 + 0.865102·u`); the Fig 9F Control `b` needs 10 digits. How they were chosen is not known.
- **Other sheets.** The other 33 sheets of S1 Data have no run of at least 8 values on draws 0–2999 (check 8). S2 Data was not available locally and was not checked.

## Open checks

- The figshare dataset named in the Data Availability statement was not retrieved; it may hold the original recordings or other versions of these sheets.
- The bioRxiv preprint (10.1101/2020.04.01.020164) was not compared with the sheets.
- Whether the plotted figure panels use these sheet values, and whether Fig 9, 10 and 11 share one Control group (the article does not say), were not checked. Raw pClamp recordings or the "custom Matlab" code were not available.

## Technical notes

- `np.random.RandomState(5489).random_sample(n)` equals MATLAB's `rng('default'); rand(n,1)`. Each draw uses two 32-bit Mersenne Twister words; "draw k" counts doubles from 0. Octave loads the equivalent state from `mt19937_seed5489_state.txt`.
- Full-precision cells pass when |published − generated| ≤ 1e-12; rounded cells when the published cell equals `round(generated, d)`, d = 5 or 6.
- The constants `a`, `b` are the shortest decimals that reproduce each column. For rounded columns the choice is not unique: the "Generator details" table below, written from the screen's own fits, lists other valid constants for the four re-listed Control columns (for example `10.452702 + 1.405683 u` for Fig 10B). It covers 131 of the 192 cells; Fig 7E and the other Fig 7F columns are only in `replay.py`.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pbio.3001432.s007.xlsx [Fig 10B], column 'mEPSC Amplitudes following MOV10 RNAi and Bicuculline treatm' | `np.random.seed(5489)`, then `10.452702 + 1.405683 * np.random.random_sample(902)` | `rng('default')`, then `10.452702 + 1.405683 * rand(902, 1)` | 890–901 | 12 of 12 |
| F2B1 | pbio.3001432.s007.xlsx [Fig 10C], column 'mEPSC Frequencies following MOV10 RNAi and Bicuculline treat' | `np.random.seed(5489)`, then `5.55650033 + 0.74086759 * np.random.random_sample(927)` | `rng('default')`, then `5.55650033 + 0.74086759 * rand(927, 1)` | 915–926 | 12 of 12 |
| F3B1 | pbio.3001432.s007.xlsx [Fig 11B], column 'mEPSC Amplitudes following Trim32 RNAi and Bicuculline treat' | `np.random.seed(5489)`, then `10.452702 + 1.405683 * np.random.random_sample(902)` | `rng('default')`, then `10.452702 + 1.405683 * rand(902, 1)` | 890–901 | 12 of 12 |
| F4B1 | pbio.3001432.s007.xlsx [Fig 11C], column 'mEPSC Frequencies following Trim32 RNAi and Bicuculline trea' | `np.random.seed(5489)`, then `5.55650033 + 0.74086759 * np.random.random_sample(927)` | `rng('default')`, then `5.55650033 + 0.74086759 * rand(927, 1)` | 915–926 | 12 of 12 |
| F5B1 | pbio.3001432.s007.xlsx [Fig 7F], column 'Rapamycin' | `np.random.seed(5489)`, then `4.752 + 1.9008 * np.random.random_sample(1013)` | `rng('default')`, then `4.752 + 1.9008 * rand(1013, 1)` | 1004–1012 | 9 of 9 |
| F6B1 | pbio.3001432.s007.xlsx [Fig 9F], column 'MOV10 RNAi #1' | `np.random.seed(5489)`, then `7.0598 + 1.279744 * np.random.random_sample(915)` | `rng('default')`, then `7.0598 + 1.279744 * rand(915, 1)` | 902–914 | 13 of 13 |
| F6B2 | pbio.3001432.s007.xlsx [Fig 9F], column 'mEPSC Amplitudes following MOV10 RNAi' | `np.random.seed(5489)`, then `10.4527 + 1.405690866 * np.random.random_sample(902)` | `rng('default')`, then `10.4527 + 1.405690866 * rand(902, 1)` | 890–901 | 12 of 12 |
| F6B3 | pbio.3001432.s007.xlsx [Fig 9F], column 'MOV10 RNAi #2' | `np.random.seed(5489)`, then `6.4883 + 0.865102 * np.random.random_sample(890)` | `rng('default')`, then `6.4883 + 0.865102 * rand(890, 1)` | 878–889 | 12 of 12 |
| F7B1 | pbio.3001432.s007.xlsx [Fig 9G], column 'MOV10 RNAi #1' | `np.random.seed(5489)`, then `4.9856 + 0.69189 * np.random.random_sample(952)` | `rng('default')`, then `4.9856 + 0.69189 * rand(952, 1)` | 939–951 | 13 of 13 |
| F7B2 | pbio.3001432.s007.xlsx [Fig 9G], column 'mEPSC Frequencies following MOV10 RNAi' | `np.random.seed(5489)`, then `5.5565 + 0.740868 * np.random.random_sample(927)` | `rng('default')`, then `5.5565 + 0.740868 * rand(927, 1)` | 915–926 | 12 of 12 |
| F7B3 | pbio.3001432.s007.xlsx [Fig 9G], column 'MOV10 RNAi #2' | `np.random.seed(5489)`, then `5.1324 + 2.370554 * np.random.random_sample(939)` | `rng('default')`, then `5.1324 + 2.370554 * rand(939, 1)` | 927–938 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PLoS-Biology-2021-PMC8610276-10.1371--journal.pbio.3001432-mepsc-homeostatic-scaling.csv` | transcription of S1 Data sheets Fig 7E, 7F, 9F, 9G, 10B, 10C, 11B, 11C (sheet, cell, column, row, published) |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB / GNU Octave |
| `checks.py` | the supporting observations above |
| `compare.csv` | published, generated and difference for each of the 192 cells |
| `screen/` | the 12 unmatched columns as a CSV and the saved `rngdetect screen` result for them |
| `requirements.txt` | `numpy`, `scipy`, `openpyxl` (the last only for check 8) |
| `sources/` | S1 Data copy, not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding statement). "This work was supported by Ramalingaswami Fellowship (BT/RLF/Re-entry/32/2011) from the Department of Biotechnology, Government of India (www.dbtindia.gov.in) and core funding by the National Brain Research Centre (www.nbrc.ac.in) to S.B. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
