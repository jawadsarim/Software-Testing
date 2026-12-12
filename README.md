# Software-Testing
All the work done in the course **CSSE 604 Software Testing** (Morning Program 2026), University of Karachi, Department of Computer Science (UBIT).

Student: Syed Sarim Jawad Zaidi, seat number B22110106080. Instructor: Sir Hussain Saleem.

| Folder | Contents |
|---|---|
| [`QA-Report/`](QA-Report/) | Quality assurance bug report: 100 defects on the Hyundai Nishat Motors website. Word + PDF in `output/`, generated from `report-data.json` |
| [`QC-Report/`](QC-Report/) | Quality control report: Chapter 10 simulation, micro dataset (the 100 QA defects) and macro dataset (SECOM semiconductor data). Word + PDF in `output/` |
| [`Assignments/`](Assignments/) | Course assignments (Assignment 01: Quality Engineering and Business Statistics) |
| [`Research-Manuscript/`](Research-Manuscript/) | Research manuscript: an empirical quality assessment of an automotive dealer website in Pakistan |
| [`Portfolio/`](Portfolio/) | Final portfolio PDF (QC part, QA report and certificates) and the script that builds it |

## QA report: how to update
1. Fill in `QA-Report/report-data.json` (student details, application, environments, features, tools, links) and add one entry per bug to `bugs`.
2. Put screenshots in `QA-Report/screenshots/` and list their file names in the bug's `screenshots` field.
3. Mark the techniques you used in `QA-Report/techniques.json` (`"applied": true`).
4. Run `./QA-Report/build.sh` → `QA-Report/output/<seat>_<name>_QA.docx` and `.pdf`.

Earlier versions of the report are kept in [`QA-Report/versions/`](QA-Report/versions/), one PDF per milestone.

## QC report: how to run
The simulations are GNU Octave / MATLAB scripts. Run each one from its own folder:
- `QC-Report/simulation/qc_simulation.m`: the Chapter 10 problems and the Monte Carlo experiments
- `QC-Report/micro/qc_micro.m`: Pareto analysis and p chart of the 100 QA defects
- `QC-Report/macro/qc_macro.m`: p chart, x̄ and R charts and acceptance sampling on the SECOM data

The report is built by `QC-Report/scripts/build_qc_report.py` after `QC-Report/scripts/qc_charts.py` makes the charts. `qc_macro_check.py` is an independent Python check of the macro results.
