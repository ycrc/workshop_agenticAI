---
name: temperature-plotting
description: Analyze and visualize the synthetic daily temperature dataset using approved data-cleaning, aggregation, and plotting methods. Use for temperature analysis or figure requests in this project.
---

# Temperature plotting

## Environment
If Python or a Python library is needed, load and activate the available environment first:

```bash
module load miniconda
conda activate python-common
```

Create runnable analysis and plotting scripts so the work can be reproduced. Use paths relative to the project root (or resolve the project root from the script location), and document how to run the scripts. Do not install packages or create environments; use the existing `python-common` environment and report any missing dependency.

## Data and quality checks
1. Read `data/README.md` and the CSV's first line before loading the table. The first line is metadata in the form `# temperature_unit: <unit>`; the header is on line 2. Parse the declared unit, then load the table with the metadata line skipped (for example, `pandas.read_csv(path, skiprows=1)`). Preserve the declared unit; do not convert or scale values. If metadata is missing, unsupported, or conflicts with the documentation, stop and ask the user.
2. Keep the source CSV read-only. Check date parsing, duplicate dates, blank TMAX/TMIN values, absent dates against the expected daily calendar, and records where TMAX is below TMIN. Summarize anomalies and their counts; never silently repair or invent observations.
3. Before analysis, create `PLAN.md` with the proposed cleaning workflow, metrics, date range, aggregation, completeness thresholds, trend methods, figures, and outputs. Make data cleaning the first analysis step. Review and agree on the plan with the user before executing it; update the plan if decisions change. Follow the approved `PLAN.md`; if a necessary choice is missing, ask before proceeding. Save cleaned data to a new file and clearly document exclusions, flags, or approved reconstruction.

## Aggregation
- Daily mean is `(TMAX + TMIN) / 2` and is valid only when both values are present. For separate TMAX/TMIN averages, use valid observations for each metric unless the approved plan says to use paired days. Report valid counts and denominators.
- Aggregate directly from daily observations, not by averaging unweighted period averages. Weekly periods run Monday–Sunday and are identified by their start date; monthly and annual periods use calendar boundaries.
- Seasons are MAM, JJA, SON, and DJF unless the plan specifies otherwise. Assign December to the following winter year. The coverage starts on 1994-12-01, which supports winter 1995; 1994 is an incomplete boundary year. The coverage ends on 2024-12-31, so winter 2025 is incomplete. Keep incomplete periods distinct and visible; do not silently drop them.
- For each period and metric, calculate coverage against the expected calendar days, including leap days. Follow the plan's completeness threshold. Distinguish observed, missing, and approved imputed values and report their counts separately. Do not interpolate unless the plan explicitly approves a method.

## Figures
- Apply this skill's `research.mplstyle` using a path resolved relative to the skill directory. Produce comparable figures with true chronological dates (or season year for seasonal comparisons), appropriate date ticks, readable legends, and axis limits that support comparison.
- Label the temperature axis with the declared unit (for example, `Temperature (°C)`). Identify the metric, aggregation resolution, time period, and synthetic-data status in titles, labels, or an unobtrusive annotation. Add trend lines only if approved or requested, and label them clearly.
- When comparing metrics, use consistent styles: TMIN blue `#0072B2` (solid, circle), TMAX orange `#D55E00` (dashed, square), and daily mean green `#009E73` (dash-dot, triangle). For season comparisons, use spring `#009E73`, summer `#D55E00`, autumn `#E69F00`, and winter `#0072B2`; use panels or distinct line styles when also comparing metrics. Use markers sparingly on dense series.
- Keep the style's 8 × 6 inch (4:3) canvas, transparent background, Arial with DejaVu Sans fallback, 16 pt title, 14 pt axis labels, 12 pt tick and legend text, 2 pt lines, and 6 pt markers. Remove top and right spines and disable gridlines. Place the legend upper right unless it overlaps data; use a transparent, frameless, single-column legend.
- Save each requested plot as a transparent PNG at 300 DPI (2400 × 1800 pixels). Do not use tight bounding-box cropping. Do not create PDF, SVG, or other figure formats.
- Also create one combined PNG containing every individual plot PNG generated for the current task, arranged so all plots remain readable. Do not include unrelated PNGs.

## Outputs and validation
- Save runnable scripts in `scripts/`, cleaned data and aggregated tables with counts and coverage in appropriate output folders, and individual and combined figures in `figures/`. Scripts must implement the approved plan end to end, run from the documented project environment, and avoid modifying the source CSV or overwriting existing outputs without approval. Use descriptive filenames that identify each artifact and, for figures and tables, the metric, resolution, and period.
- Independently verify a sample of aggregation calculations. Create or update `AUDIT.md` with data-quality findings and decisions, calculation spot-checks, key methods and parameters, script paths and rerun instructions, environment/package versions where available, output paths, and any deviations from `PLAN.md`.
- Before reporting completion, rerun the documented scripts (or verify their reproducibility in the agreed environment) and validate the PNG dimensions, labels, units, synthetic-data marking, calculations, period boundaries, completeness handling, legend readability, and absence of plot overlap. Report all output paths and any deviations from the approved plan or these standards.
