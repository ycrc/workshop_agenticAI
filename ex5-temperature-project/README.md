# Exercise 5: Temperature data project

Run a small research project on 30 years of daily temperature data with an agent. Start by choosing an approach, then agree on a plan before letting the agent carry it out.

## Files and data

| File | Description |
|---|---|
| [.claude/skills/temperature-plotting/SKILL.md](.claude/skills/temperature-plotting/SKILL.md) | Project instructions for data checks, aggregation, figures, and validation |
| [.claude/skills/temperature-plotting/research.mplstyle](.claude/skills/temperature-plotting/research.mplstyle) | Matplotlib figure style |
| [data/README.md](data/README.md) | Dataset format, units, coverage, and known characteristics |
| [data/nyc_daily_temperature_synthetic.csv](data/nyc_daily_temperature_synthetic.csv) | About 10,700 days of **synthetic** NYC-style daily highs and lows in °C, 1994-12-01 to 2024-12-31; blank values and missing dates are intentional |

## Questions to consider before starting

Use these questions to choose an analysis before approving `PLAN.md`. There is no single correct choice; ask the agent to explain trade-offs and record your decisions.

| Decision question | Options to consider |
|---|---|
| What time resolution answers your question? | Monthly is a manageable overview; seasonal highlights recurring seasons; annual smooths short-term variation; weekly or daily shows finer detail but can be noisier. |
| Which temperature metric will you study? | TMAX (daily high), TMIN (daily low), or daily mean. A daily mean requires both TMAX and TMIN to be present. |
| How will you handle blank temperature values? | Exclude the missing value for that metric; for daily mean, exclude the day unless both values exist; or consider imputation only if you can justify and approve a method. |
| How will you handle dates absent from the file? | Keep them missing and include them in the expected-day coverage denominator; do not treat absent dates as if they were observed. |
| How complete must a period be to report its average? | Keep all periods and show coverage; set a minimum such as 80% or 90%; or require complete periods. Choose a threshold that fits your question and compare alternatives if the choice matters. |
| What should happen to incomplete periods at the boundaries? | Flag and show them separately, or exclude them from comparisons while documenting why. For seasonal analysis, remember that December belongs to the following winter. |
| Should you include a trend line? | Start without one; add a clearly labeled linear trend if it supports your question; or compare another justified method. Do not interpret a trend in synthetic data as evidence about real weather. |
| What will you verify? | Independently recalculate selected periods, check valid-day counts and coverage, compare output files with the original input, and rerun the documented scripts. |

**Suggested first-time setup:** monthly TMIN from 1995–2024; leave missing observations missing; require at least 90% coverage for a period average; flag incomplete boundary periods; start without a trend line. Treat this as a starting proposal—not a rule—and agree on any changes with the agent before execution.

You can ask the agent: “Help me choose a metric, time resolution, missing-data policy, and completeness threshold. Explain the trade-offs, recommend a simple approach, then save the proposed workflow in `PLAN.md` for me to review. Do not begin the analysis until I approve it.”

## Get started

Start Claude Code **in this folder** so it finds the project skill:

```bash
cd ex5-temperature-project
claude
```

## Task

**Goal:** Find out how temperatures changed from 1995 to 2024, and produce figures you would trust enough to share.

1. **Plan.** Press `Shift+Tab` until the agent is in plan mode. Use your selected approach (or ask the agent to help you choose), and have it save the proposed cleaning and analysis workflow in `PLAN.md`. The plan must begin with data cleaning. It should check for:
   - Missing TMAX or TMIN values
   - Missing dates, found by comparing against the full daily calendar
   - Duplicate dates and days where TMAX is lower than TMIN
   - Incomplete periods at the start and end of the data

   Review the plan, decide how to handle each data problem and whether to add trend lines, then approve it before execution. Cleaned data must go to a new file; never modify the original CSV.

2. **Execute.** Choose how closely to follow along: approve each step, or let the agent run the whole approved plan and review the results at the end. Have the agent record data-quality decisions, calculation spot-checks, and deviations from `PLAN.md` in `AUDIT.md`.

3. **Review.** Check the outputs, `PLAN.md`, and `AUDIT.md`. Ask the agent to verify a sample of its calculations and explain any deviations from the approved plan.

## Reproducibility

- Keep the original CSV unchanged. Save runnable analysis and plotting scripts in `scripts/`, with cleaned data, aggregated tables, and figures in their documented output folders.
- To rerun Python scripts in the intended environment, load and activate `python-common`:

  ```bash
  module load miniconda
  conda activate python-common
  ```

- Record the exact script command(s), required packages and versions, input and output paths, and any parameters or random seeds in `AUDIT.md`. Record agreed methods and cleaning decisions in `PLAN.md`; document validation spot-checks and deviations in `AUDIT.md`.
- Reproduce the results by running the documented command(s) from the project folder. Check the generated tables and figures against the recorded outputs. Do not overwrite existing outputs without approval.

## What to check

- The original CSV was not modified.
- Missing values, missing dates, and incomplete periods were handled as agreed in `PLAN.md`.
- For seasonal analysis, December is counted in the following year's winter.
- Figures show the unit (°C) and are labeled as synthetic data.
- Scripts can be rerun using the commands and environment documented in `AUDIT.md`.
- `PLAN.md` records the approved methods; `AUDIT.md` records checks, versions, outputs, and deviations.
