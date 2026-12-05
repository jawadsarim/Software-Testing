# Simulation video: recording plan (about 5 to 6 minutes)

Record the screen with Xbox Game Bar (Win + G) or OBS, microphone on. Open MATLAB (or MATLAB Online) with the folder `QC-Report/simulation` as the current folder. Keep your face or name visible at the start if the instructor wants it.

## 0:00 Introduction (20 s)
Say: "I am Syed Sarim Jawad Zaidi, seat B22110106080, CSSE 604. This video shows the simulation for the quality control part, with a micro dataset (my 100 QA defects) and a macro dataset (SECOM), Chapter 10 of Levin and Rubin."

## 0:20 Show the script (30 s)
Open `qc_simulation.m` in the editor. Scroll slowly and say: "This script holds the data from my assignment, the control chart factors, the formulas for x-bar, R, p and c charts, the Pareto chart, acceptance sampling, and two Monte Carlo experiments."

## 0:50 Worked example: TransCarolina (1 min 15 s)
Run the whole script by typing `qc_simulation` in the command window. When the first lines appear, point at them:
- "Centre line 63.0, upper limit 68.7, lower limit 57.3. R-bar 11.85, R chart limit 23.7."
- "All four Friday means are above the upper limit, so the process is out of control on Fridays."
- "With Fridays removed: centre 61.2, limits 56.3 to 66.2, and the process is in control."
Open `figures/5_1a_transcarolina.png` and then `5_1a_transcarolina_revised.png`. Say: "In control does not mean meeting the 60 second goal. The process needs redesign."

## 2:05 The rest of the textbook problems (1 min 15 s)
Scroll through the command window output and point at each block:
- Global Bank: "limits 47.92 and 52.08, all points inside, but shift 2 averages higher than shift 1."
- R&H Bloch: "z is 0.80, below 1.645, so the firm meets its goal; the p chart shows a rise before 15 April."
- Photomatic: "p chart and c chart both in control."
- Pareto: "wallboard and electrical cause 67.9 percent."
- Acceptance sampling: "producer's risk 0.264, consumer's risk 0.403 for n = 100, c = 1; AOQL 0.75 percent."
Show `figures/5_4a_pareto.png` and `figures/5_5c_oc_curve.png`.

## 3:20 Monte Carlo experiments (45 s)
Point at the last lines of the output:
- "False alarm rate 0.0026, theory is 0.0027."
- "A shift of one standard deviation is detected in about 3.4 samples, matching the theory 3.4."
- "Random sampling of 200,000 lots gives acceptance 0.7361 at 1 percent, matching the exact 0.7358."
Show `figures/macro_arl.png`.

## 4:05 Micro dataset: my 100 QA defects (1 min)
Open `QC-Report/micro`, run `qc_micro` (current folder `micro`). Say:
- "These are the 100 defects from my QA report. Content and pages, and forms and booking flows, hold 81 percent of them and 79 percent of the weighted risk."
- "The p chart of Medium and High defects has no point outside the limits; the limit is 0.8648."
Show the figure window or `micro_output.txt`.

## 5:05 Macro dataset: SECOM big data (1 min 15 s)
Open `QC-Report/macro`, run `qc_macro` (current folder `macro`). Say:
- "SECOM has 1,567 production runs and 590 sensors; 104 runs failed, 6.64 percent."
- "In the p chart, samples 1, 4, 5 and 27 are above the upper limit 0.1732, so the process was not in control."
- "Sensor 104 shows a sustained shift: 234 of 253 sample means are outside the limits."
- "With sampling plan n = 20, c = 1 on 15 real lots, the Monte Carlo acceptance 0.634 matches the exact 0.637."

## 6:20 Verification and close (30 s)
Open the report PDF at the verification sections (sections 5.4, 6.5 and 7). Say: "All 24 hand-calculated figures match the simulation; four differ only in the last digit because of rounding. Thank you."

## Tips
- Run the script once before recording so the figures exist, then run it again on camera.
- If MATLAB asks for the Statistics Toolbox: the script does not need it.
- Total length is about 7 minutes; trim the Monte Carlo part if the instructor wants it shorter.
- Save the video as `B22110106080_Syed_Sarim_Jawad_Zaidi_QC_video.mp4` and put it in `QC-Report/video/`.
