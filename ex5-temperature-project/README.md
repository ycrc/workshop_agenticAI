# Exercise 5: Temperature data project

Run a small research project on 30 years of daily temperature data with an agent. Start in plan mode, agree on a plan with the agent, then let it carry out the work your way.

| File | Description |
|---|---|
| [.claude/skills/temperature-plotting/](.claude/skills/temperature-plotting/) | Project skill: data-quality checks, aggregation rules, figure style and audit steps |
| [data/README.md](data/README.md) | Dataset documentation |
| `data/nyc_daily_temperature_synthetic.csv` | About 10,700 days of **synthetic** NYC-style daily high/low temperatures in °C, 1994-12-01 to 2024-12-31. Includes blank values and missing dates on purpose |

## Getting started

Start Claude Code **in this folder** so it finds the skill:

```bash
cd ex5-temperature-project
claude
```

## Task

**Goal:** Find out how temperatures changed from 1995 to 2024, and produce figures you would trust enough to share.

First, choose what to analyze. Pick one option from each list, or compare several:

| Choice | Options |
|---|---|
| Time resolution | Daily, weekly, monthly, seasonal or annual |
| Temperature metric | Daily high (TMAX), daily low (TMIN) or daily mean ((TMAX + TMIN) / 2) |

1. **Plan.** Press `Shift+Tab` until the agent is in plan mode, then describe your goal and choices, for example:

   ```
   I want to see how the monthly mean of daily low temperatures changed from 1995 to 2024
   in data/nyc_daily_temperature_synthetic.csv. Check the data quality first, then propose
   a plan for the analysis and figures.
   ```

   Make sure the plan starts with **data cleaning** before any analysis. The data has problems on purpose, so the plan should check for:

   - Missing TMAX or TMIN values
   - Missing dates, found by comparing against the full daily calendar
   - Duplicate dates, and days where TMAX is lower than TMIN
   - Incomplete periods at the start and end of the data

   Cleaned data should go to a new file; the original CSV must stay unchanged.

   Read the plan and ask about anything that is unclear. Decide with the agent how to handle each data problem (for example, exclude it, flag it, or require a minimum number of valid days per period), and whether to add trend lines. Approve the plan when you are happy with it.

2. **Execute.** Choose how closely to follow along: approve each step, or let the agent run the whole plan and review the results at the end.

3. **Review.** Check the outputs yourself, and ask the agent to verify a sample of its calculations.

## What to check

- The original CSV was not modified
- Missing values, missing dates and incomplete periods were handled as agreed in the plan
- For seasonal analysis: December is counted in the following year's winter
- The figures show the unit (°C) and are labeled as synthetic data
- The scripts can be rerun to reproduce the results
