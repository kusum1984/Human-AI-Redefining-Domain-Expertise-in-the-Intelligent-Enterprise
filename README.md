# Human + AI: Redefining Domain Expertise in the Intelligent Enterprise
### Healthcare Case Study — Synthetic Data, Analysis & Figures

This repository contains the full reproducible code, synthetic dataset, and
generated figures for the research paper:

> **"Human + AI: Redefining Domain Expertise in the Intelligent Enterprise —
> A Healthcare Case Study on Faster Decisions, Workflow Automation, and
> Patient Satisfaction through Human–AI Collaboration."**

The paper studies whether accurate **domain modeling** — not raw AI model
capability — is the key driver of enterprise value when deploying AI systems
in expert-driven domains. It uses a healthcare emergency-department (ED)
case study of a Human+AI clinical documentation and triage-support copilot.

Because real patient-level clinical data cannot be publicly shared, all
results are generated from a **synthetic dataset** whose effect sizes are
calibrated to ranges reported in the peer-reviewed literature (see paper
references). This repo lets anyone regenerate the exact dataset, statistics,
and figures used in the paper.

---

## Repository Structure

```
.
├── src/
│   └── generate_synthetic_data_and_figures.py   # single script: generates data, stats, and all 4 figures
├── data/
│   └── synthetic_ed_data.csv                     # generated synthetic dataset (4,800 simulated ED encounters)
├── figures/
│   ├── fig1_time.png                             # Figure 1: documentation & triage time
│   ├── fig2_accuracy.png                         # Figure 2: diagnostic concordance by experience level
│   ├── fig3_satisfaction.png                     # Figure 3: patient satisfaction trend
│   └── fig4_boxplot.png                          # Figure 4: documentation time distribution
├── requirements.txt
├── LICENSE
└── README.md
```

## What the Script Does

`src/generate_synthetic_data_and_figures.py`:

1. Generates a synthetic dataset of **4,800 simulated ED encounters** across
   5 hospital sites and a 6-month rollout window, split between a
   `Baseline (No AI)` condition and a `Human+AI` condition, stratified by
   clinician experience level (Novice / Intermediate / Expert).
2. Computes four outcome variables per encounter:
   - Clinical documentation time (minutes)
   - Time-to-triage decision (minutes)
   - Diagnostic concordance with confirmed diagnosis (%)
   - Patient-reported satisfaction (1-5 scale)
3. Runs descriptive statistics, Welch's t-tests, and Cohen's d effect sizes
   comparing the two conditions.
4. Saves the dataset to `data/synthetic_ed_data.csv`.
5. Generates and saves all four paper figures to `figures/`.

## How to Reproduce

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
python src/generate_synthetic_data_and_figures.py
```

This will regenerate `data/synthetic_ed_data.csv` and all PNG figures in
`figures/`, and print the summary statistics and hypothesis-test results to
the console.

## Data Disclaimer

All data in this repository is **synthetically generated** using
parametric random distributions calibrated to published effect-size ranges.
**No real patient data, protected health information (PHI), or data from
any real hospital system was used at any point.** This dataset and code are
provided solely to support the reproducibility and transparency of the
accompanying research paper's methodology.

## Citation

If you reference this work, please cite the accompanying paper:

```
Human + AI: Redefining Domain Expertise in the Intelligent Enterprise —
A Healthcare Case Study on Faster Decisions, Workflow Automation, and
Patient Satisfaction through Human-AI Collaboration. (2026).
Code and data: https://github.com/<your-username>/<your-repo-name>
```

## License

Code is released under the MIT License (see `LICENSE`). See individual
citations in the paper for licensing of any external reference material.
