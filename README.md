# Analysis and figure code for a neurosurgical technology financing study

This repository accompanies the manuscript **Institutional Financing and Published Human Evidence Among United States Neurosurgical Technology Companies**.

It contains the analysis and figure-plotting code and the **aggregate** data needed to reproduce the three manuscript figures and the reported cumulative-incidence horizons. **Company-level PitchBook records are licensed and are not included.** The curves and tables here are supplied aggregate outputs; this repository does not re-estimate competing-risk models or bootstrap intervals from raw records.

## Requirements

Python 3, with:

```bash
python -m pip install -r requirements.txt
```

`requirements.txt` lists `matplotlib` and `Pillow`. Arial is preferred for the figures, with Helvetica and DejaVu Sans as fallbacks. Fonts and library versions can change text metrics and export dimensions slightly.

## Reproduce the figures

From the repository root:

```bash
python plot_figures.py
```

By default, PNG, SVG, EPS, and RGB 1200-dpi TIFF files are written to `outputs/`. An alternative destination can be set with `--output-dir`.

## Files

| File | Role |
|---|---|
| `plot_figures.py` | Runner. Loads `inputs/figure_data.json`, calls the plotting functions, and writes manuscript-numbered figure files. |
| `original_plotting.py` | Plotting and export functions used to produce the three figures. |
| `inputs/figure_data.json` | Aggregate baseline counts and the two cumulative-incidence step series (years and percents) used by the plotting functions. |
| `inputs/figure_1_company_flow.csv` | Aggregate stage counts for the company-selection flow diagram (Figure 1). |
| `inputs/figure_2_baseline_evidence.csv` | Aggregate baseline evidence-maturity counts and percentages (Figure 2; denominator 124 companies). |
| `inputs/figure_3_cumulative_incidence.csv` | Aggregate step coordinates for publication and competing business-exit incidence (Figure 3). |
| `inputs/figure_3_reported_horizons_and_intervals.csv` | Reported estimates, confidence intervals, and numbers at risk at 1, 2, 3, 5, and 10 years. The figure itself plots the two point-estimate curves without confidence bands. |
| `requirements.txt` | Python dependencies. |
| `LICENSE` | MIT License. |

Figure numbering in the manuscript is: Figure 1, company flow; Figure 2, baseline evidence maturity; Figure 3, cumulative incidence of publication and competing business exit. In the original plotting functions the curve plot was labeled Figure 1 and the flow diagram Figure 3; `plot_figures.py` writes files under the manuscript numbering.

## Data use

Company-level financing, publication, and event-time records were obtained from PitchBook under license and cannot be shared. Do not add licensed microdata to this repository.
